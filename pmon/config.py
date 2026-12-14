from dataclasses import dataclass, field
import os, sys

@dataclass
class SysConfig:
    _core_count : int | None = field(init=False, default= None)

    @property
    def core_count(self) -> int:
        if self._core_count is None:
            raise RuntimeError("CPU core count is not properly set")
        return self._core_count

    #Initalize sys config
    def init_config(self):
        self._get_cpu_count()

    #Intended to keep private.
    def _get_cpu_count(self):
        cpu_cores = os.cpu_count()
        if cpu_cores is None:
            raise RuntimeError("CPU cores count could not be determined")

        self._core_count = cpu_cores


settings = SysConfig()



