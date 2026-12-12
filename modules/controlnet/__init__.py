
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_847cbdc933'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()

import comfy.model_management as model_management

from .canny import CannyDetector
from .hed import HEDdetector
from .leres import LeresDetector
from .utils import annotator_wrapper


def canny(image, low_threshold, high_threshold):
    annotator = CannyDetector()

    low_threshold = int(low_threshold * 255)
    high_threshold = int(high_threshold * 255)

    def annotate(np_image):
        return annotator(np_image, low_threshold=low_threshold, high_threshold=high_threshold)

    return annotator_wrapper(image, annotate)


def leres(image, rm_nearest, rm_background, annotator_model):
    annotator = _om.guarded_hf_call(LeresDetector.from_pretrained, annotator_model).to(model_management.get_torch_device())

    rm_nearest = rm_nearest * 100
    rm_background = (1.0 - rm_background) * 100

    def annotate(np_image):
        return annotator(np_image, thr_a=rm_background, thr_b=rm_nearest)

    out = annotator_wrapper(image, annotate)

    del annotator

    return out


def hed(image, annotator_model):
    annotator = _om.guarded_hf_call(HEDdetector.from_pretrained, annotator_model).to(model_management.get_torch_device())

    def annotate(np_image):
        return annotator(np_image, safe=True)

    out = annotator_wrapper(image, annotate)

    del annotator

    return out
