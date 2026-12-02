import numpy as np
from pymodaq_data import DataCalculated

from pymodaq_utils.utils import ThreadCommand
from pymodaq_data.data import DataToExport, Axis
from pymodaq_gui.parameter import Parameter

from pymodaq.control_modules.viewer_utility_classes import DAQ_Viewer_base, comon_parameters, main
from pymodaq.utils.data import DataFromPlugins

from pymodaq_plugins_mockexamples.daq_viewer_plugins.plugins_2D.daq_2Dviewer_BSCamera import DAQ_2DViewer_BSCamera

from pymodaq_plugins_teaching.hardware.beam import beam_properties


class DAQ_2DViewer_BSCamera_Modifie(DAQ_2DViewer_BSCamera):

     def grab_data(self, Naverage=1, **kwargs):
        dte = self.average_data(Naverage)
        dwa = dte[0]
        data_array = dwa[0]


        x, y, d_major, d_minor, phi = beam_properties(data_array)

        dwa1=DataCalculated(name="BeamParams1",
                           data= [np.atleast_1d(x), np.atleast_1d(y)],
                           labels=['x','y'])

        dwa2=DataCalculated(name="BeamParams2",
                           data= [np.atleast_1d(d_major), np.atleast_1d(d_minor)],
                           labels=['d_major','d_minor'])

        dwa3=DataCalculated(name="BeamParams3",
                           data= [np.atleast_1d(phi)*180/np.pi],
                           labels=['phi'])

        dte.append(dwa1)
        dte.append(dwa2)
        dte.append(dwa3)

        self.dte_signal.emit(dte)

if __name__ == '__main__':
    main(__file__)
