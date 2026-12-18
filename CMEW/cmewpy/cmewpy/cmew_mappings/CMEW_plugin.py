# (C) British Crown Copyright 2026, Met Office.
# Please see LICENSE.md for license details.
#
# This code is based on the following:
# https://github.com/MetOffice/eucleia-ext-cdds/blob/main/hadgem3ga6_mappings/hadgem3ga6_plugin.py
"""
Contains the code for the CMEW plugin.
"""
import os
from typing import Any, Dict
import iris.cube
from mip_convert.plugins.base.base_plugin import BaseMappingPlugin


class CMEWMappingPlugin(BaseMappingPlugin):
    """
    Plugin for CMEW GC5 and GC6 models
    """

    def __init__(self):
        data_dir = os.path.join(
            os.path.dirname(os.path.realpath(__file__)), "data"
        )
        super(CMEWMappingPlugin, self).__init__("CMEW", data_dir)
        self.input_variables: Dict[str, iris.cube.Cube] = {}

    def evaluate_expression(
        self, expression: Any, input_variables: Dict[str, iris.cube.Cube]
    ) -> iris.cube.Cube:
        """
        Update the iris Cube containing in the input variables list
        by evaluating the given expression.

        :param expression: Expression to be evaluated
        :type expression: Any
        :param input_variables: The input variables required to produce the
            MIP requested variable in the form {input_variable_name: cube}.
        :type input_variables: Dict[str, Cube]
        :return: The updated iris Cube
        :rtype: Cube
        """
        self.input_variables = input_variables
        return eval(expression)
