# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreRuntimeRequestBodyInvokeConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'url_match_type': 'str'
    }

    attribute_map = {
        'url_match_type': 'url_match_type'
    }

    def __init__(self, url_match_type=None):
        r"""CreateCoreRuntimeRequestBodyInvokeConfig

        The model defined in huaweicloud sdk

        :param url_match_type: **参数解释**: 智能体运行时调用URL的匹配模式 - ACCURATE_MATCH: 运行时调用URL为精确匹配，只支持/runtimes/{runtime_name}/invocations的调用路径。 - PREFIX_MATCH: 运行时调用URL为前缀匹配，支持/runtimes/{runtime_name}/invocations以及/runtimes/{runtime_name}/invocations/{custom_path}的调用路径。 **约束限制**: 不涉及。 **取值范围**: - ACCURATE_MATCH - PREFIX_MATCH **默认值**: ACCURATE_MATCH 
        :type url_match_type: str
        """
        
        

        self._url_match_type = None
        self.discriminator = None

        if url_match_type is not None:
            self.url_match_type = url_match_type

    @property
    def url_match_type(self):
        r"""Gets the url_match_type of this CreateCoreRuntimeRequestBodyInvokeConfig.

        **参数解释**: 智能体运行时调用URL的匹配模式 - ACCURATE_MATCH: 运行时调用URL为精确匹配，只支持/runtimes/{runtime_name}/invocations的调用路径。 - PREFIX_MATCH: 运行时调用URL为前缀匹配，支持/runtimes/{runtime_name}/invocations以及/runtimes/{runtime_name}/invocations/{custom_path}的调用路径。 **约束限制**: 不涉及。 **取值范围**: - ACCURATE_MATCH - PREFIX_MATCH **默认值**: ACCURATE_MATCH 

        :return: The url_match_type of this CreateCoreRuntimeRequestBodyInvokeConfig.
        :rtype: str
        """
        return self._url_match_type

    @url_match_type.setter
    def url_match_type(self, url_match_type):
        r"""Sets the url_match_type of this CreateCoreRuntimeRequestBodyInvokeConfig.

        **参数解释**: 智能体运行时调用URL的匹配模式 - ACCURATE_MATCH: 运行时调用URL为精确匹配，只支持/runtimes/{runtime_name}/invocations的调用路径。 - PREFIX_MATCH: 运行时调用URL为前缀匹配，支持/runtimes/{runtime_name}/invocations以及/runtimes/{runtime_name}/invocations/{custom_path}的调用路径。 **约束限制**: 不涉及。 **取值范围**: - ACCURATE_MATCH - PREFIX_MATCH **默认值**: ACCURATE_MATCH 

        :param url_match_type: The url_match_type of this CreateCoreRuntimeRequestBodyInvokeConfig.
        :type url_match_type: str
        """
        self._url_match_type = url_match_type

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
        if not isinstance(other, CreateCoreRuntimeRequestBodyInvokeConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
