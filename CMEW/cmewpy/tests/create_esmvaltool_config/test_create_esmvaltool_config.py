#!/usr/bin/env python
# (C) Crown Copyright 2024-2026, Met Office.
# The LICENSE.md file contains full licensing details.
from cmewpy.create_esmvaltool_config.create_esmvaltool_config import (
    amend_site_config,
    amend_user_config,
)


def test_amend_site_config():
    mock_site_local_data_key = "mock_local_key"
    mock_site_config_defaults = {
        "projects": {
            "CMIP6": {
                "data": {
                    "mock_local_key": {
                        "type": "type.to.copy",
                        "rootpath": "/path/to/data/to/be/copied",
                        "dirname_template": (
                            "{project}/{activity}/{and}/{other}/{fields}"
                        ),
                        "filename_template": (
                            "{template}_{to}_{be}_{copied}*.nc"
                        ),
                    }
                }
            },
            "Other_data": {
                "data": {
                    "mock_local_key": {
                        "type": "other.type.of.data",
                        "rootpath": "/path/to/different/data",
                        "dirname_template": "{some}/{different}/{fields}",
                        "filename_template": "{a}_{b}_{c}*.nc",
                    }
                }
            },
        }
    }
    mock_cmew_data_for_esmval_dir = "/path/to/CMEW/data"
    expected = {
        "projects": {
            "CMIP6": {
                "data": {
                    "mock_local_key": {
                        "type": "type.to.copy",
                        "rootpath": "/path/to/data/to/be/copied",
                        "dirname_template": (
                            "{project}/{activity}/{and}/{other}/{fields}"
                        ),
                        "filename_template": (
                            "{template}_{to}_{be}_{copied}*.nc"
                        ),
                    }
                }
            },
            "Other_data": {
                "data": {
                    "mock_local_key": {
                        "type": "other.type.of.data",
                        "rootpath": "/path/to/different/data",
                        "dirname_template": "{some}/{different}/{fields}",
                        "filename_template": "{a}_{b}_{c}*.nc",
                    }
                }
            },
            "ESMVal": {
                "data": {
                    "mock_local_key": {
                        "type": "type.to.copy",
                        "filename_template": (
                            "{template}_{to}_{be}_{copied}*.nc"
                        ),
                        "rootpath": "/path/to/CMEW/data",
                        "dirname_template": (
                            "{project}/{institute}/{dataset}/{exp}"
                            "/{ensemble}/{mip}/{short_name}/{grid}/{version}"
                        ),
                    }
                }
            },
        }
    }
    actual = amend_site_config(
        mock_site_config_defaults,
        mock_site_local_data_key,
        mock_cmew_data_for_esmval_dir,
    )
    assert actual == expected


def test_amend_user_config():
    mock_user_config_defaults = {
        "other_field": "a string",
        "output_dir": "/default/output/dir/to/overwrite",
        "max_parallel_tasks": "null",
    }
    mock_max_parallel_tasks = "99"
    mock_output_dir = "/given/output/dir"
    actual = amend_user_config(
        mock_user_config_defaults,
        mock_max_parallel_tasks,
        mock_output_dir,
    )
    expected = {
        "other_field": "a string",
        "output_dir": "/given/output/dir",
        "max_parallel_tasks": 99,
        "remove_preproc_dir": False,
    }
    assert actual == expected


def test_amend_user_config_leaves_download_dir_unset():
    actual = amend_user_config({}, "1", "/given/output/dir")
    assert "download_dir" not in actual


def test_amend_site_config_adds_esgf_data_source(monkeypatch):
    monkeypatch.setenv("MOCK_DATADIR", "/mock/data")
    mock_site_config_defaults = {
        "projects": {
            "CMIP6": {
                "data": {
                    "mock_local_key": {
                        "type": "type.to.copy",
                        "rootpath": "/path/to/data",
                        "dirname_template": "{project}/{activity}",
                        "filename_template": "{short_name}*.nc",
                    }
                }
            },
        }
    }
    actual = amend_site_config(
        mock_site_config_defaults,
        "mock_local_key",
        "/path/to/CMEW/data",
        "$MOCK_DATADIR/climate_data",
    )
    assert actual["projects"]["CMIP6"]["data"]["esgf-pyclient"] == {
        "type": "esmvalcore.io.esgf.ESGFDataSource",
        "download_dir": "/mock/data/climate_data",
        "priority": 10,
    }
    assert "esgf-pyclient" not in actual["projects"]["ESMVal"]["data"]


def test_amend_site_config_overrides_cmip6_rootpath(monkeypatch):
    monkeypatch.setenv("MOCK_DATADIR", "/mock/data")
    mock_site_config_defaults = {
        "projects": {
            "CMIP6": {
                "data": {
                    "mock_local_key": {
                        "type": "type.to.copy",
                        "rootpath": "/path/to/default/cmip6",
                        "dirname_template": "{project}/{activity}",
                        "filename_template": "{short_name}*.nc",
                    }
                }
            },
        }
    }
    actual = amend_site_config(
        mock_site_config_defaults,
        "mock_local_key",
        "/path/to/CMEW/data",
        rootpath_cmip6="$MOCK_DATADIR/cmip6",
    )
    cmip6_source = actual["projects"]["CMIP6"]["data"]["mock_local_key"]
    esmval_source = actual["projects"]["ESMVal"]["data"]["mock_local_key"]
    assert cmip6_source["rootpath"] == "/mock/data/cmip6"
    assert cmip6_source["dirname_template"] == "{project}/{activity}"
    assert esmval_source["rootpath"] == "/path/to/CMEW/data"
