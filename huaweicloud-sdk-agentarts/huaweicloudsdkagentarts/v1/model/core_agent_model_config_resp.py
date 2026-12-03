# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentModelConfigResp:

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
        'provider_name': 'str',
        'model_id': 'str',
        'model_name': 'str'
    }

    attribute_map = {
        'provider_id': 'provider_id',
        'provider_name': 'provider_name',
        'model_id': 'model_id',
        'model_name': 'model_name'
    }

    def __init__(self, provider_id=None, provider_name=None, model_id=None, model_name=None):
        r"""CoreAgentModelConfigResp

        The model defined in huaweicloud sdk

        :param provider_id: **参数解释**： 模型提供商ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type provider_id: str
        :param provider_name: **参数解释**： 模型提供商名称。 **取值范围**： 长度为0-64个字符。
        :type provider_name: str
        :param model_id: **参数解释**： 模型ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。
        :type model_id: str
        :param model_name: **参数解释**： 模型名称。 **取值范围**： 长度为0-128个字符。
        :type model_name: str
        """
        
        

        self._provider_id = None
        self._provider_name = None
        self._model_id = None
        self._model_name = None
        self.discriminator = None

        if provider_id is not None:
            self.provider_id = provider_id
        if provider_name is not None:
            self.provider_name = provider_name
        if model_id is not None:
            self.model_id = model_id
        if model_name is not None:
            self.model_name = model_name

    @property
    def provider_id(self):
        r"""Gets the provider_id of this CoreAgentModelConfigResp.

        **参数解释**： 模型提供商ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The provider_id of this CoreAgentModelConfigResp.
        :rtype: str
        """
        return self._provider_id

    @provider_id.setter
    def provider_id(self, provider_id):
        r"""Sets the provider_id of this CoreAgentModelConfigResp.

        **参数解释**： 模型提供商ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param provider_id: The provider_id of this CoreAgentModelConfigResp.
        :type provider_id: str
        """
        self._provider_id = provider_id

    @property
    def provider_name(self):
        r"""Gets the provider_name of this CoreAgentModelConfigResp.

        **参数解释**： 模型提供商名称。 **取值范围**： 长度为0-64个字符。

        :return: The provider_name of this CoreAgentModelConfigResp.
        :rtype: str
        """
        return self._provider_name

    @provider_name.setter
    def provider_name(self, provider_name):
        r"""Sets the provider_name of this CoreAgentModelConfigResp.

        **参数解释**： 模型提供商名称。 **取值范围**： 长度为0-64个字符。

        :param provider_name: The provider_name of this CoreAgentModelConfigResp.
        :type provider_name: str
        """
        self._provider_name = provider_name

    @property
    def model_id(self):
        r"""Gets the model_id of this CoreAgentModelConfigResp.

        **参数解释**： 模型ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :return: The model_id of this CoreAgentModelConfigResp.
        :rtype: str
        """
        return self._model_id

    @model_id.setter
    def model_id(self, model_id):
        r"""Sets the model_id of this CoreAgentModelConfigResp.

        **参数解释**： 模型ID。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），例如0451ff49-3c47-4049-851c-51c23fe7fe69。

        :param model_id: The model_id of this CoreAgentModelConfigResp.
        :type model_id: str
        """
        self._model_id = model_id

    @property
    def model_name(self):
        r"""Gets the model_name of this CoreAgentModelConfigResp.

        **参数解释**： 模型名称。 **取值范围**： 长度为0-128个字符。

        :return: The model_name of this CoreAgentModelConfigResp.
        :rtype: str
        """
        return self._model_name

    @model_name.setter
    def model_name(self, model_name):
        r"""Sets the model_name of this CoreAgentModelConfigResp.

        **参数解释**： 模型名称。 **取值范围**： 长度为0-128个字符。

        :param model_name: The model_name of this CoreAgentModelConfigResp.
        :type model_name: str
        """
        self._model_name = model_name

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
        if not isinstance(other, CoreAgentModelConfigResp):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
