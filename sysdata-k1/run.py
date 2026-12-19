from  sysdata_pkgs.core import DataDump
from sysdata_pkgs.save_data import DataDumpJson
from sysdata_pkgs.theme import *
from sysdata_pkgs.VERSION import Version

data_pc = DataDump()()
DataDumpJson()(data_raw=data_pc)

print(f'{Version.name} -> {Version.version}\tby {Version.by}')
print(f"{RED}={END}"*64)
print(f"{GREEN}System:\t\t{END}{BLUE}{data_pc['system']}{END}")
print(f"{GREEN}hostname:\t{END}{S_RED}{data_pc['netname']}{END}")
print(f"{GREEN}Name distro:\t{END}{S_GREEN}{data_pc['linux']['NAME']}{END}")
print(f"{GREEN}Machine:\t{END}{RED}{data_pc['machine']}{END}")
print(f"{RED}={END}"*64)
