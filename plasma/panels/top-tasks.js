// Top bar: [Workspace ▽] [task buttons] ........ [pager] [tray] [clock]
removePanels();
var top = makePanel("top", 38);
addWorkspaceMenu(top, true);
addTaskButtons(top);
addRightSide(top, true);
