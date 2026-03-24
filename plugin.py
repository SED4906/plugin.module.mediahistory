import json
import xbmcplugin
import xbmcaddon
import xbmcvfs
import xbmcgui

addon = xbmcaddon.Addon()
addon_handle = int(sys.argv[1])

histfile = xbmcvfs.translatePath("special://profile/addon_data/plugin.module.mediahistory/mediaHistory.json")
if xbmcvfs.exists(histfile):
    f = xbmcvfs.File(histfile)
    try:
        lines = json.load(f)
    except Exception:
        lines = []
    for line in lines:
        li = xbmcgui.ListItem(line["label"])
        li.setLabel2(line["label2"])
        li.setPath(line["path"])
        li.setArt({"thumb": line["thumb"]})
        xbmcplugin.addDirectoryItem(addon_handle, line["path"], li)
xbmcplugin.endOfDirectory(addon_handle)
    