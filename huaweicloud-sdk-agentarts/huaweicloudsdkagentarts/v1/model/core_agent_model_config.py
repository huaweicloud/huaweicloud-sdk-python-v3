# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentModelConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'provider_id': 'str',
        'model_id': 'str'
    }

    attribute_map = {
        'provider_id': 'provider_id',
        'model_id': 'model_id'
    }

    def __init__(self, provider_id=None, model_id=None):
        r"""CoreAgentModelConfig

        The model defined in huaweicloud sdk

        :param provider_id: **参数解释**： 模型提供商ID，模型网关界面打开控制台刷新后可以获取模型供应商ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type provider_id: str
        :param model_id: **参数解释**： 模型ID，在模型网关界面打开模型提供商后通过控制台刷新可以获取模型ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。
        :type model_id: str
        """
        
        

        self._provider_id = None
        self._model_id = None
        self.discriminator = None

        self.provider_id = provider_id
        self.model_id = model_id

    @property
    def provider_id(self):
        r"""Gets the provider_id of this CoreAgentModelConfig.

        **参数解释**： 模型提供商ID，模型网关界面打开控制台刷新后可以获取模型供应商ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The provider_id of this CoreAgentModelConfig.
        :rtype: str
        """
        return self._provider_id

    @provider_id.setter
    def provider_id(self, provider_id):
        r"""Sets the provider_id of this CoreAgentModelConfig.

        **参数解释**： 模型提供商ID，模型网关界面打开控制台刷新后可以获取模型供应商ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param provider_id: The provider_id of this CoreAgentModelConfig.
        :type provider_id: str
        """
        self._provider_id = provider_id

    @property
    def model_id(self):
        r"""Gets the model_id of this CoreAgentModelConfig.

        **参数解释**： 模型ID，在模型网关界面打开模型提供商后通过控制台刷新可以获取模型ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :return: The model_id of this CoreAgentModelConfig.
        :rtype: str
        """
        return self._model_id

    @model_id.setter
    def model_id(self, model_id):
        r"""Sets the model_id of this CoreAgentModelConfig.

        **参数解释**： 模型ID，在模型网关界面打开模型提供商后通过控制台刷新可以获取模型ID。 **约束限制**： 必须为UUID格式，不能为空。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。 **默认取值**： 不涉及。

        :param model_id: The model_id of this CoreAgentModelConfig.
        :type model_id: str
        """
        self._model_id = model_id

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
        if not isinstance(other, CoreAgentModelConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
