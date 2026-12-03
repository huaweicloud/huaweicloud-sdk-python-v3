# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCustomModelProviderModelRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'model_id': 'str',
        'custom_model_provider_id': 'str',
        'body': 'UpdateCustomModelProviderModelRequestBody'
    }

    attribute_map = {
        'model_id': 'model_id',
        'custom_model_provider_id': 'custom_model_provider_id',
        'body': 'body'
    }

    def __init__(self, model_id=None, custom_model_provider_id=None, body=None):
        r"""UpdateCustomModelProviderModelRequest

        The model defined in huaweicloud sdk

        :param model_id: **参数解释：** 模型配置ID。 获取方式：通过查询模型服务列表接口获取。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值：** 不涉及。 
        :type model_id: str
        :param custom_model_provider_id: **参数解释：** 模型提供商ID。 获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 &gt; 模型”，单击“模型”,进入详情界面。 2. 在模型提供商详情页面的“基本信息”页签中的“ID”处复制ID即可。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$，例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值：** 不涉及。 
        :type custom_model_provider_id: str
        :param body: Body of the UpdateCustomModelProviderModelRequest
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderModelRequestBody`
        """
        
        

        self._model_id = None
        self._custom_model_provider_id = None
        self._body = None
        self.discriminator = None

        self.model_id = model_id
        self.custom_model_provider_id = custom_model_provider_id
        if body is not None:
            self.body = body

    @property
    def model_id(self):
        r"""Gets the model_id of this UpdateCustomModelProviderModelRequest.

        **参数解释：** 模型配置ID。 获取方式：通过查询模型服务列表接口获取。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值：** 不涉及。 

        :return: The model_id of this UpdateCustomModelProviderModelRequest.
        :rtype: str
        """
        return self._model_id

    @model_id.setter
    def model_id(self, model_id):
        r"""Sets the model_id of this UpdateCustomModelProviderModelRequest.

        **参数解释：** 模型配置ID。 获取方式：通过查询模型服务列表接口获取。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 **默认取值：** 不涉及。 

        :param model_id: The model_id of this UpdateCustomModelProviderModelRequest.
        :type model_id: str
        """
        self._model_id = model_id

    @property
    def custom_model_provider_id(self):
        r"""Gets the custom_model_provider_id of this UpdateCustomModelProviderModelRequest.

        **参数解释：** 模型提供商ID。 获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 模型”，单击“模型”,进入详情界面。 2. 在模型提供商详情页面的“基本信息”页签中的“ID”处复制ID即可。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$，例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值：** 不涉及。 

        :return: The custom_model_provider_id of this UpdateCustomModelProviderModelRequest.
        :rtype: str
        """
        return self._custom_model_provider_id

    @custom_model_provider_id.setter
    def custom_model_provider_id(self, custom_model_provider_id):
        r"""Sets the custom_model_provider_id of this UpdateCustomModelProviderModelRequest.

        **参数解释：** 模型提供商ID。 获取方式： 1. 进入AgentArts平台，在左侧导航栏选择“托管与运行 > 模型”，单击“模型”,进入详情界面。 2. 在模型提供商详情页面的“基本信息”页签中的“ID”处复制ID即可。 **约束限制：** 长度固定为36字符，必须为UUID格式。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$，例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值：** 不涉及。 

        :param custom_model_provider_id: The custom_model_provider_id of this UpdateCustomModelProviderModelRequest.
        :type custom_model_provider_id: str
        """
        self._custom_model_provider_id = custom_model_provider_id

    @property
    def body(self):
        r"""Gets the body of this UpdateCustomModelProviderModelRequest.

        :return: The body of this UpdateCustomModelProviderModelRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderModelRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateCustomModelProviderModelRequest.

        :param body: The body of this UpdateCustomModelProviderModelRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCustomModelProviderModelRequestBody`
        """
        self._body = body

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, UpdateCustomModelProviderModelRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
