// Grasshopper script component, Rhino 8, C#. For reading only.
// Inputs:  widths  List Access, Type hint double
//          step    Item Access, Type hint double
// Outputs: standard, waste

using System;
using System.Collections.Generic;
using System.Linq;
using Grasshopper.Kernel;

public class Script_Instance : GH_ScriptInstance
{
    private void RunScript(List<double> widths, double step,
                           ref object standard, ref object waste)
    {
        if (widths == null || widths.Count == 0 || step <= 0)
        {
            standard = new List<double>();
            waste = 0.0;
            return;
        }
        var sizes = widths
            .Select(w => step * Math.Ceiling(w / step - 1e-9))
            .ToList();
        standard = sizes;
        waste = sizes.Sum() - widths.Sum();
    }
}
