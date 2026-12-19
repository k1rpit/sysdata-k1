import platform

class  DataDump:
    def __call__(self) -> dict:
        data = {}
        data["machine"]=platform.machine()
        data["netname"]=platform.node()
        data["system"]=platform.system()
        data["linux"]=platform.freedesktop_os_release()
        return data



