from dataclasses import dataclass, field
import os, mmap

@dataclass
class SysConfig:
    _core_count : int | None = field(init=False, default= None)
    _page_size : int | None = field(init=False, default=None)

    @property
    def core_count(self) -> int:
        if self._core_count is None:
            raise RuntimeError("CPU core count is not properly set")
        return self._core_count

    @property
    def page_size(self) -> int:
        if self._page_size is None:
            raise RuntimeError("Paze size is not properly set")
        return self._page_size

    #Initalize sys config
    def init_config(self):
        self._get_cpu_count()
        self._get_page_size()

    #Intended to keep private.
    def _get_cpu_count(self):
        cpu_cores = os.cpu_count()
        if cpu_cores is None:
            raise RuntimeError("CPU cores count could not be determined")
        self._core_count = cpu_cores

    #PageSize
    def _get_page_size(self):
        self._page_size = mmap.PAGESIZE


settings = SysConfig()



