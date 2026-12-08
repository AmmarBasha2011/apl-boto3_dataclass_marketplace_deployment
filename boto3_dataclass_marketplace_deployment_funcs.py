"""مولّد تلقائياً — مكتبة boto3_dataclass_marketplace_deployment لـ APL.

مكتبة boto3_dataclass_marketplace_deployment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boto3_dataclass_marketplace_deployment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_FUNCS = {
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_اجريمينت_يد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.agreementId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_تاجس": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.tags",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_ديبلويمينت_باراميتير_يد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.deploymentParameterId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_ريساورك_ارن": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.resourceArn",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريسبونس_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterResponse.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_اجريمينت_يد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.agreementId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_تاجس": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.tags",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_ديبلويمينت_باراميتير": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.deploymentParameter",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_ضرب_يد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.productId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_كاتالوج": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.catalog",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_كلينت_توكين": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.clientToken",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_بوت_ديبلويمينت_باراميتير_ريكويست_يكسبيراتيون_تاريخ": "boto3_dataclass_marketplace_deployment.type_defs.PutDeploymentParameterRequest.expirationDate",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_تاج_ريساورك_ريكويست": "boto3_dataclass_marketplace_deployment.type_defs.TagResourceRequest",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_تاج_ريساورك_ريكويست_تاجس": "boto3_dataclass_marketplace_deployment.type_defs.TagResourceRequest.tags",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_تاج_ريساورك_ريكويست_ريساورك_ارن": "boto3_dataclass_marketplace_deployment.type_defs.TagResourceRequest.resourceArn",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_تاج_ريساورك_ريكويست_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.TagResourceRequest.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_تاج_ريساورك_ريكويست_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.TagResourceRequest.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ديبلويمينت_باراميتير_ينبوت": "boto3_dataclass_marketplace_deployment.type_defs.DeploymentParameterInput",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ديبلويمينت_باراميتير_ينبوت_اسم": "boto3_dataclass_marketplace_deployment.type_defs.DeploymentParameterInput.name",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ديبلويمينت_باراميتير_ينبوت_سيكريت_نص": "boto3_dataclass_marketplace_deployment.type_defs.DeploymentParameterInput.secretString",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ديبلويمينت_باراميتير_ينبوت_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.DeploymentParameterInput.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ديبلويمينت_باراميتير_ينبوت_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.DeploymentParameterInput.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_HTTP_ستاتوس_كود": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.HTTPStatusCode",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_HTTP_هيديرس": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.HTTPHeaders",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_إعادة_محاولة_محاولات": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.RetryAttempts",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_ريكويست_يد": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.RequestId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ريسبونس_ميتاداتا_هوست_يد": "boto3_dataclass_marketplace_deployment.type_defs.ResponseMetadata.HostId",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_فيلد": "boto3_dataclass_marketplace_deployment.type_defs.field",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceResponse",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_تاجس": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceResponse.tags",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceResponse.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceResponse.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceRequest",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_ريساورك_ارن": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceRequest.resourceArn",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceRequest.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.ListTagsForResourceRequest.make_one",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ونتاج_ريساورك_ريكويست": "boto3_dataclass_marketplace_deployment.type_defs.UntagResourceRequest",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ونتاج_ريساورك_ريكويست_تاج_مفاتيح": "boto3_dataclass_marketplace_deployment.type_defs.UntagResourceRequest.tagKeys",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ونتاج_ريساورك_ريكويست_ريساورك_ارن": "boto3_dataclass_marketplace_deployment.type_defs.UntagResourceRequest.resourceArn",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ونتاج_ريساورك_ريكويست_ماك_كثير": "boto3_dataclass_marketplace_deployment.type_defs.UntagResourceRequest.make_many",
    "بوتو_3_داتاكلاس_ماركيتبلاك_ديبلويمينت_نوع_ديفس_ونتاج_ريساورك_ريكويست_ماك_واحد": "boto3_dataclass_marketplace_deployment.type_defs.UntagResourceRequest.make_one",
}

BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_CONSTS = {
}

IMPORT_MODULES = ['boto3_dataclass_marketplace_deployment', 'boto3_dataclass_marketplace_deployment.caster', 'boto3_dataclass_marketplace_deployment.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:boto3_dataclass_marketplace_deployment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_HELP = [
    "# boto3_dataclass_marketplace_deployment - مكتبة boto3_dataclass_marketplace_deployment للغة APL",
]

_BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boto3_dataclass_marketplace_deployment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_CONSTS:
        return BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_CONSTS[word]
    if word in BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_FUNCS:
        return BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTO3_DATACLASS_MARKETPLACE_DEPLOYMENT_TOKEN.sub(_boto3_dataclass_marketplace_deployment_replace, text)
