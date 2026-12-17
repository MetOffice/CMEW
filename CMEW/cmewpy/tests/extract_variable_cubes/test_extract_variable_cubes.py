# (C) Crown Copyright 2026, Met Office.
# The LICENSE.md file contains full licensing details.
"""Unit tests for extract_variable_cubes.py"""
from pathlib import Path

import iris
import numpy as np
import pytest
from cmewpy.extract_variable_cubes import extract_variable_cubes
from iris.coords import AuxCoord, DimCoord
from iris.cube import Cube, CubeList

iris.FUTURE.save_split_attrs = True


def _make_dummy_cube(
    var_name: str = "tas",
    standard_name: str | None = "air_temperature",
    long_name: str | None = None,
    with_time: bool = True,
    shape: tuple[int, ...] = (3,),
) -> Cube:
    """Return a minimal in-memory iris Cube."""
    data = np.zeros(shape, dtype=np.float32)
    cube = Cube(
        data,
        var_name=var_name,
        standard_name=standard_name,
        long_name=long_name,
    )
    if with_time:
        time_coord = DimCoord(
            np.arange(shape[0], dtype=np.float64),
            standard_name="time",
            units="days since 2000-01-01",
        )
        cube.add_dim_coord(time_coord, 0)
    return cube


class TestRetrieveVariableList:
    def test_parses_valid_lines(self, tmp_path):
        """Valid lines are parsed into (mip, variable) pairs."""
        content = "AERmon/cdnc: cdnc\nAmon/tas: tas\n"
        p = tmp_path / "vars.txt"
        p.write_text(content)
        result = extract_variable_cubes.retrieve_variable_list(p)
        assert result == [("AERmon", "cdnc"), ("Amon", "tas")]

    def test_skips_empty_lines(self, tmp_path):
        """Blank lines are ignored."""
        content = "\nAmon/tas: tas\n\n"
        p = tmp_path / "vars.txt"
        p.write_text(content)
        result = extract_variable_cubes.retrieve_variable_list(p)
        assert result == [("Amon", "tas")]

    def test_raises_on_malformed_token(self, tmp_path):
        """A token without a slash raises ValueError."""
        content = "tas: no_slash_here\nAmon/tas: tas\n"
        p = tmp_path / "vars.txt"
        p.write_text(content)
        with pytest.raises(ValueError, match="Malformed variable token"):
            extract_variable_cubes.retrieve_variable_list(p)

    def test_raises_on_empty_file(self, tmp_path):
        """A file with no variables raises ValueError."""
        p = tmp_path / "vars.txt"
        p.write_text("")
        with pytest.raises(ValueError, match="No variables found"):
            extract_variable_cubes.retrieve_variable_list(p)


class TestLoadModelRuns:
    def test_loads_yaml(self, tmp_path):
        """Model run metadata is loaded from YAML."""
        content = "u-abc:\n  activity: ESMVal\n  institute: MOHC\n"
        p = tmp_path / "model_runs.yml"
        p.write_text(content)
        result = extract_variable_cubes.load_model_runs(p)
        assert result == {"u-abc": {"activity": "ESMVal", "institute": "MOHC"}}


class TestCubeMatchesVariable:
    def test_matches_var_name(self):
        """A cube matches on its var_name."""
        cube = _make_dummy_cube(var_name="tas")
        assert (
            extract_variable_cubes.cube_matches_variable(cube, "tas") is True
        )

    def test_matches_standard_name(self):
        """A cube matches on its standard_name."""
        cube = _make_dummy_cube(var_name="x", standard_name="air_temperature")
        assert (
            extract_variable_cubes.cube_matches_variable(
                cube, "air_temperature"
            )
            is True
        )

    def test_matches_long_name(self):
        """A cube matches on its long_name."""
        cube = _make_dummy_cube(
            var_name="x", standard_name=None, long_name="My Variable"
        )
        assert (
            extract_variable_cubes.cube_matches_variable(cube, "My Variable")
            is True
        )

    def test_no_match(self):
        """A cube with no matching name does not match."""
        cube = _make_dummy_cube(var_name="tas")
        assert (
            extract_variable_cubes.cube_matches_variable(cube, "pr") is False
        )


class TestCubeHasTimeCoordinate:
    def test_true_when_time_present(self):
        """A cube with a time coordinate returns True."""
        cube = _make_dummy_cube(with_time=True)
        assert extract_variable_cubes.cube_has_time_coordinate(cube) is True

    def test_false_when_no_time(self):
        """A cube without a time coordinate returns False."""
        cube = _make_dummy_cube(with_time=False)
        assert extract_variable_cubes.cube_has_time_coordinate(cube) is False


class TestSanitizeCubeForOutput:
    def test_removes_orog_by_var_name(self):
        """An aux coord with var_name orog is removed."""
        cube = _make_dummy_cube(shape=(3, 2, 2), with_time=True)
        lat = DimCoord([0.0, 1.0], standard_name="latitude", units="degrees")
        lon = DimCoord([0.0, 1.0], standard_name="longitude", units="degrees")
        cube.add_dim_coord(lat, 1)
        cube.add_dim_coord(lon, 2)
        orog = AuxCoord(
            np.zeros((2, 2), dtype=np.float32),
            var_name="orog",
        )
        cube.add_aux_coord(orog, (1, 2))
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        assert not any(c.var_name == "orog" for c in cleaned.aux_coords)

    def test_removes_surface_altitude_by_standard_name(self):
        """An aux coord with standard_name surface_altitude is removed."""
        cube = _make_dummy_cube(shape=(3, 2, 2), with_time=True)
        lat = DimCoord([0.0, 1.0], standard_name="latitude", units="degrees")
        lon = DimCoord([0.0, 1.0], standard_name="longitude", units="degrees")
        cube.add_dim_coord(lat, 1)
        cube.add_dim_coord(lon, 2)
        orog = AuxCoord(
            np.zeros((2, 2), dtype=np.float32),
            standard_name="surface_altitude",
            units="m",
        )
        cube.add_aux_coord(orog, (1, 2))
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        assert not any(
            c.standard_name == "surface_altitude" for c in cleaned.aux_coords
        )

    def test_removes_surface_altitude_by_long_name(self):
        """An aux coord with long_name Surface Altitude is removed."""
        cube = _make_dummy_cube(shape=(3, 2, 2), with_time=True)
        lat = DimCoord([0.0, 1.0], standard_name="latitude", units="degrees")
        lon = DimCoord([0.0, 1.0], standard_name="longitude", units="degrees")
        cube.add_dim_coord(lat, 1)
        cube.add_dim_coord(lon, 2)
        orog = AuxCoord(
            np.zeros((2, 2), dtype=np.float32),
            long_name="Surface Altitude",
            units="m",
        )
        cube.add_aux_coord(orog, (1, 2))
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        assert not any(
            c.long_name == "Surface Altitude" for c in cleaned.aux_coords
        )

    def test_leaves_unrelated_aux_coords_intact(self):
        """Aux coords unrelated to orography are kept."""
        cube = _make_dummy_cube(shape=(3,), with_time=True)
        aux = AuxCoord(
            np.zeros(3, dtype=np.float32),
            var_name="some_other_coord",
        )
        cube.add_aux_coord(aux, 0)
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        assert any(
            c.var_name == "some_other_coord" for c in cleaned.aux_coords
        )

    def test_returns_copy_not_original(self):
        """A new cube is returned and the input is untouched."""
        cube = _make_dummy_cube()
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        assert cleaned is not cube

    def test_converts_pressure_coord_from_hpa_to_pa(self):
        """An air_pressure coordinate in hPa is converted to Pa."""
        cube = _make_dummy_cube(shape=(3, 2), with_time=True)
        plev = DimCoord(
            [1000.0, 200.0],
            standard_name="air_pressure",
            units="hPa",
            bounds=[[1100.0, 900.0], [250.0, 150.0]],
        )
        cube.add_dim_coord(plev, 1)
        cleaned = extract_variable_cubes.sanitize_cube_for_output(cube)
        cleaned_plev = cleaned.coord("air_pressure")
        assert str(cleaned_plev.units) == "Pa"
        assert cleaned_plev.points.tolist() == [100000.0, 20000.0]
        assert cleaned_plev.bounds.tolist() == [
            [110000.0, 90000.0],
            [25000.0, 15000.0],
        ]
        assert str(cube.coord("air_pressure").units) == "hPa"


class TestPickMatchingCube:
    def test_returns_unique_timed_match(self):
        """A single matching timed cube is returned."""
        cube = _make_dummy_cube(var_name="tas", with_time=True)
        result = extract_variable_cubes.pick_matching_cube(
            CubeList([cube]), "tas", Path("dummy.nc")
        )
        assert result is cube

    def test_prefers_timed_cube_over_untimed_match(self):
        """A timed match is chosen over an untimed match."""
        timed = _make_dummy_cube(var_name="tas", with_time=True)
        untimed = _make_dummy_cube(var_name="tas", with_time=False)
        result = extract_variable_cubes.pick_matching_cube(
            CubeList([untimed, timed]), "tas", Path("dummy.nc")
        )
        assert result is timed

    def test_raises_when_no_match(self):
        """ValueError is raised if no cube matches the variable."""
        cube = _make_dummy_cube(var_name="pr", with_time=True)
        with pytest.raises(ValueError, match="Could not find"):
            extract_variable_cubes.pick_matching_cube(
                CubeList([cube]), "tas", Path("dummy.nc")
            )

    def test_raises_when_match_has_no_time(self):
        """ValueError is raised if the only match has no time coordinate."""
        cube = _make_dummy_cube(var_name="tas", with_time=False)
        with pytest.raises(ValueError, match="no time coordinate"):
            extract_variable_cubes.pick_matching_cube(
                CubeList([cube]), "tas", Path("dummy.nc")
            )

    def test_raises_on_multiple_timed_matches_without_var_name(self):
        """Ambiguous timed matches with no var_name match raise ValueError."""
        c1 = _make_dummy_cube(
            var_name="other", standard_name="air_temperature", with_time=True
        )
        c2 = _make_dummy_cube(
            var_name="other2", standard_name="air_temperature", with_time=True
        )
        with pytest.raises(ValueError, match="multiple timed cubes"):
            extract_variable_cubes.pick_matching_cube(
                CubeList([c1, c2]), "air_temperature", Path("dummy.nc")
            )

    def test_uses_var_name_to_disambiguate_multiple_timed_matches(self):
        """A unique var_name match resolves multiple timed matches."""
        c1 = _make_dummy_cube(
            var_name="tas", standard_name="air_temperature", with_time=True
        )
        c2 = _make_dummy_cube(
            var_name="other", standard_name="air_temperature", with_time=True
        )
        result = extract_variable_cubes.pick_matching_cube(
            CubeList([c1, c2]), "tas", Path("dummy.nc")
        )
        assert result is c1

    def test_ignores_orog_cube_not_matching_variable(self):
        """A separate orog cube is ignored when picking the variable."""
        orog = _make_dummy_cube(
            var_name="orog",
            standard_name="surface_altitude",
            with_time=False,
        )
        tas = _make_dummy_cube(var_name="tas", with_time=True)
        result = extract_variable_cubes.pick_matching_cube(
            CubeList([orog, tas]), "tas", Path("dummy.nc")
        )
        assert result is tas


class TestFindFiles:
    def test_returns_sorted_nc_files(self, tmp_path):
        """NetCDF files are returned in sorted order."""
        config = {
            "activity": "ESMVal",
            "institute": "MOHC",
            "model_id": "UKESM1-0-LL",
            "experiment_id": "amip-u-abc",
            "variant_label": "r1i1p1f1",
        }
        base = (
            tmp_path
            / "GCModelDev"
            / "ESMVal"
            / "MOHC"
            / "UKESM1-0-LL"
            / "amip-u-abc"
            / "r1i1p1f1"
            / "Amon"
            / "tas"
        )
        base.mkdir(parents=True)
        (base / "tas_b.nc").touch()
        (base / "tas_a.nc").touch()
        result = extract_variable_cubes.find_files(
            tmp_path, config, "Amon", "tas"
        )
        assert [f.name for f in result] == ["tas_a.nc", "tas_b.nc"]

    def test_raises_when_dir_missing(self, tmp_path):
        """FileNotFoundError is raised if the directory is missing."""
        config = {
            "activity": "ESMVal",
            "institute": "MOHC",
            "model_id": "UKESM1-0-LL",
            "experiment_id": "amip-u-abc",
            "variant_label": "r1i1p1f1",
        }
        with pytest.raises(FileNotFoundError, match="No directory"):
            extract_variable_cubes.find_files(
                tmp_path, config, "Amon", "missing_var"
            )

    def test_raises_when_dir_has_no_netcdf_files(self, tmp_path):
        """FileNotFoundError is raised if the directory has no .nc files."""
        config = {
            "activity": "ESMVal",
            "institute": "MOHC",
            "model_id": "UKESM1-0-LL",
            "experiment_id": "amip-u-abc",
            "variant_label": "r1i1p1f1",
        }
        dataset_root = (
            tmp_path
            / "GCModelDev"
            / "ESMVal"
            / "MOHC"
            / "UKESM1-0-LL"
            / "amip-u-abc"
            / "r1i1p1f1"
            / "Amon"
            / "tas"
        )
        dataset_root.mkdir(parents=True)
        with pytest.raises(FileNotFoundError, match="No NetCDF files"):
            extract_variable_cubes.find_files(tmp_path, config, "Amon", "tas")


class TestOverwriteWithSingleCube:
    def test_raises_when_file_has_no_match(self, tmp_path):
        """ValueError is raised if the file has no matching cube."""
        nc_path = tmp_path / "test.nc"
        cube = _make_dummy_cube(var_name="pr", with_time=True)
        iris.save(cube, str(nc_path))

        with pytest.raises(ValueError, match="Could not find"):
            extract_variable_cubes.overwrite_with_single_cube(nc_path, "tas")

    def test_overwrites_file_with_correct_cube(self, tmp_path):
        """The file is rewritten to contain only the requested cube."""
        nc_path = tmp_path / "test.nc"
        tas = _make_dummy_cube(var_name="tas", with_time=True)
        pr = _make_dummy_cube(var_name="pr", with_time=False)
        iris.save(CubeList([tas, pr]), str(nc_path))

        extract_variable_cubes.overwrite_with_single_cube(nc_path, "tas")

        reloaded = iris.load(str(nc_path))
        assert len(reloaded) == 1
        assert reloaded[0].var_name == "tas"

    def test_temp_file_cleaned_up(self, tmp_path):
        """No temporary file is left after overwriting."""
        nc_path = tmp_path / "test.nc"
        cube = _make_dummy_cube(var_name="tas", with_time=True)
        iris.save(cube, str(nc_path))

        extract_variable_cubes.overwrite_with_single_cube(nc_path, "tas")

        temp_path = nc_path.with_suffix(".tmp.nc")
        assert not temp_path.exists()


class TestExtractVariableCubes:
    def test_overwrites_files_for_each_listed_variable(self, tmp_path):
        """Each file for each listed variable is reduced to one cube."""
        data_dir = (
            tmp_path
            / "GCModelDev"
            / "ESMVal"
            / "MOHC"
            / "UKESM1-0-LL"
            / "amip-u-abc"
            / "r1i1p1f1"
            / "Amon"
            / "tas"
        )
        data_dir.mkdir(parents=True)
        nc_path = data_dir / "tas_a.nc"
        tas = _make_dummy_cube(var_name="tas", with_time=True)
        pr = _make_dummy_cube(var_name="pr", with_time=False)
        iris.save(CubeList([tas, pr]), str(nc_path))
        model_runs_yml_fp = tmp_path / "model_runs.yml"
        model_runs_yml_fp.write_text(
            "u-abc:\n"
            "  activity: ESMVal\n"
            "  institute: MOHC\n"
            "  model_id: UKESM1-0-LL\n"
            "  experiment_id: amip-u-abc\n"
            "  variant_label: r1i1p1f1\n"
        )
        variables_dir = tmp_path / "etc"
        variables_dir.mkdir()
        (variables_dir / "variables_u-abc.txt").write_text("Amon/tas: tas\n")

        extract_variable_cubes.extract_variable_cubes(
            tmp_path, model_runs_yml_fp, variables_dir
        )

        reloaded = iris.load(str(nc_path))
        assert [cube.var_name for cube in reloaded] == ["tas"]

    def test_raises_when_variables_file_missing(self, tmp_path):
        """FileNotFoundError is raised if a dataset has no variables file."""
        model_runs_yml_fp = tmp_path / "model_runs.yml"
        model_runs_yml_fp.write_text("u-abc:\n  activity: ESMVal\n")

        with pytest.raises(
            FileNotFoundError, match="Variables file not found"
        ):
            extract_variable_cubes.extract_variable_cubes(
                tmp_path, model_runs_yml_fp, tmp_path
            )
