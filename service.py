import json
import xbmc
import xbmcaddon
import xbmcvfs

addon = xbmcaddon.Addon()
histfile = xbmcvfs.translatePath("special://profile/addon_data/plugin.module.mediahistory/mediaHistory.json")

xbmcvfs.mkdirs("special://profile/addon_data/plugin.module.mediahistory/")

class KodiPlayer(xbmc.Player):
    def __init__(self, *args, **kwargs):
        kplayer=xbmc.Player.__init__(self)

    def onPlayBackStarted(self):
        if xbmc.getCondVisibility('Player.HasMedia'):
            item = self.getPlayingItem()
            label = item.getLabel()
            label2 = item.getLabel2()
            path = item.getPath()
            thumb = item.getArt("thumb")
            if xbmcvfs.exists(histfile):
                f = xbmcvfs.File(histfile)
                try: lines = json.load(f)
                except: lines = []
                f.close()
            else: lines = []
            replayed = False
            for line in lines:
                if path != "" and path == line["path"]:
                    lines.remove(line)
                    if label != "": line.update({"label": label})
                    if label2 != "": line.update({"label2": label2})
                    if thumb != "": line.update({"thumb": thumb})
                    lines.insert(0, line)
                    replayed = True
                    break
            if not replayed:
                lines.insert(0, {"label":label,"label2":label2,"path":path,"thumb":thumb})
            if len(lines)>0:
                f = xbmcvfs.File(histfile, 'w')
                json.dump(lines, f)
                f.close()


def main():
    monitor = xbmc.Monitor()
    player = KodiPlayer()
    while not monitor.abortRequested():
        if monitor.waitForAbort(1):
            break

if __name__ == '__main__':
    main()