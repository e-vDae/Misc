from Autodesk.Revit.DB import *

uidoc = __revit__.ActiveUIDocument
doc = uidoc.Document
selection = uidoc.Selection
active_view = doc.ActiveView

selected_el_ids = selection.GetElementIds()
selected_elements = [doc.GetElement(e_id) for e_id in selected_el_ids]

#Filters
selected_walls = [e for e in selected_elements if type(e) == Wall]
selected_slabs = [e for e in selected_elements if type(e) in [Floor, RoofBase]]


# for i in selected_elements:
#     print(i.Name)

for i in selected_elements:
    for p in i.Parameters:
        if "{}".format(p.Definition.Name) == "Name":
            print("Name : " + p.AsString())