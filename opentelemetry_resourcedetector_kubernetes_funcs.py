"""مولّد تلقائياً — مكتبة opentelemetry_resourcedetector_kubernetes لـ APL.

مكتبة opentelemetry_resourcedetector_kubernetes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opentelemetry_resourcedetector_kubernetes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_FUNCS = {
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_دونوارد_API_فولوم_ريساورك_ديتيكتور": "opentelemetry_resourcedetector_kubernetes.KubernetesDownwardAPIVolumeResourceDetector",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_دونوارد_API_فولوم_ريساورك_ديتيكتور_ديتيكت": "opentelemetry_resourcedetector_kubernetes.KubernetesDownwardAPIVolumeResourceDetector.detect",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_دونوارد_API_ينفيرونمينت_ريساورك_ديتيكتور": "opentelemetry_resourcedetector_kubernetes.KubernetesDownwardAPIEnvironmentResourceDetector",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_دونوارد_API_ينفيرونمينت_ريساورك_ديتيكتور_ديتيكت": "opentelemetry_resourcedetector_kubernetes.KubernetesDownwardAPIEnvironmentResourceDetector.detect",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور_بود_ويد": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector.pod_uid",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور_ديتيكت": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector.detect",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور_رونينج_ين_كوبيرنيتيس": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector.running_in_kubernetes",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور_كجراوب_أسطر": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector.cgroup_lines",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_كوبيرنيتيس_ريساورك_ديتيكتور_كونتينير_يد": "opentelemetry_resourcedetector_kubernetes.KubernetesResourceDetector.container_id",
    "وبينتيليميتري_ريساورسيديتيكتور_كوبيرنيتيس_نوت_ين_كوبيرنيتيس": "opentelemetry_resourcedetector_kubernetes.NotInKubernetes",
}

OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_CONSTS = {
}

IMPORT_MODULES = ['opentelemetry_resourcedetector_kubernetes']
IMPORT_CHECK = r"(?<![\w.])(?:opentelemetry_resourcedetector_kubernetes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_HELP = [
    "# opentelemetry_resourcedetector_kubernetes - مكتبة opentelemetry_resourcedetector_kubernetes للغة APL",
]

_OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentelemetry_resourcedetector_kubernetes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_CONSTS:
        return OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_CONSTS[word]
    if word in OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_FUNCS:
        return OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTELEMETRY_RESOURCEDETECTOR_KUBERNETES_TOKEN.sub(_opentelemetry_resourcedetector_kubernetes_replace, text)
