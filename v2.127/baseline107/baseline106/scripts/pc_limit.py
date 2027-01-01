"""Apply the calculation budget to the Windows process tree."""
import os

BUDGET = 27_500_000_000
_job = None


def limit_pc():
    global _job
    if os.name != 'nt' or _job is not None:
        return
    import ctypes as c
    from ctypes import wintypes as w
    kernel = c.WinDLL('kernel32', use_last_error=True)
    # JOBOBJECT_EXTENDED_LIMIT_INFORMATION, as defined by winnt.h.
    class Basic(c.Structure):
        _fields_ = [('process_time', c.c_int64), ('job_time', c.c_int64),
                    ('flags', w.DWORD), ('min_working_set', c.c_size_t),
                    ('max_working_set', c.c_size_t), ('active_limit', w.DWORD),
                    ('affinity', c.c_size_t), ('priority', w.DWORD),
                    ('scheduling', w.DWORD)]
    class Extended(c.Structure):
        _fields_ = [('basic', Basic), ('io', c.c_uint64 * 6),
                    ('process_memory', c.c_size_t), ('job_memory', c.c_size_t),
                    ('peak_process', c.c_size_t), ('peak_job', c.c_size_t)]
    limits = Extended()
    limits.basic.flags = 0x200  # JOB_OBJECT_LIMIT_JOB_MEMORY
    limits.job_memory = BUDGET
    kernel.CreateJobObjectW.argtypes = [c.c_void_p, w.LPCWSTR]
    kernel.CreateJobObjectW.restype = w.HANDLE
    kernel.SetInformationJobObject.argtypes = [w.HANDLE, c.c_int, c.c_void_p, w.DWORD]
    kernel.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
    handle = kernel.CreateJobObjectW(None, None)
    if not handle or not kernel.SetInformationJobObject(handle, 9, c.byref(limits), c.sizeof(limits)):
        raise c.WinError(c.get_last_error())
    if not kernel.AssignProcessToJobObject(handle, w.HANDLE(-1)):
        raise c.WinError(c.get_last_error())
    _job = handle
