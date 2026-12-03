// Top bar with Kickoff: [Workspace] [Janelas ▽] ........ [pager] [tray] [clock]
removePanels();
var top = makePanel("top", 38);
addWorkspaceKickoff(top);
addWindowMenu(top);
addRightSide(top, true);
