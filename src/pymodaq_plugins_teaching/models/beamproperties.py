import numpy as np

from pymodaq.extensions.data_mixer.model import DataMixerModel, np  # np will be used in method eval of the formula
from pymodaq_data import DataCalculated, DataDim

from pymodaq_utils.math_utils import gauss1D, my_moment

from pymodaq_data.data import DataToExport, DataWithAxes
from pymodaq_gui.parameter import Parameter

from pymodaq.extensions.data_mixer.parser import (
    extract_data_names, split_formulae, replace_names_in_formula)

from pymodaq_plugins_teaching.hardware.beam import beam_properties
from scipy.signal import find_peaks



class DataMixerbeamproperties(DataMixerModel):

    params =[{'title': "XY", 'name': 'xy', 'type':'bool', 'value': True},
             {'title': "Ds", 'name': 'dd', 'type':'bool', 'value': True},
             {'title': "Phi", 'name': 'phi', 'type':'bool', 'value': True},
             ]


    def process_dte(self, dte: DataToExport):
        dte_processed = DataToExport('computed')

        dte_2D= dte.get_data_from_dim(DataDim.Data2D)

        if len(dte_2D)>0:

            dwa = dte_2D[0]
            data_array = dwa[0]

            x, y, d_major, d_minor, phi = beam_properties(data_array)

            if self.settings.child('xy').value():
                dwa1 = DataCalculated(name="BeamParams1",
                                      data=[np.atleast_1d(x), np.atleast_1d(y)],
                                      labels=['x', 'y'])
                dte_processed.append(dwa1)

            if self.settings.child('dd').value():
                dwa2 = DataCalculated(name="BeamParams2",
                                      data=[np.atleast_1d(d_major), np.atleast_1d(d_minor)],
                                      labels=['d_major', 'd_minor'])
                dte_processed.append(dwa2)

            if self.settings.child('phi').value():
                dwa3 = DataCalculated(name="BeamParams3",
                                      data=[np.atleast_1d(phi)],
                                      labels=['phi'])
                dte_processed.append(dwa3)

        return dte_processed
