# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RetryScopeRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'scope': 'str'
    }

    attribute_map = {
        'scope': 'scope'
    }

    def __init__(self, scope=None):
        r"""RetryScopeRequest

        The model defined in huaweicloud sdk

        :param scope: **参数解释**：需要重试开启的作业类型。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type scope: str
        """
        
        

        self._scope = None
        self.discriminator = None

        self.scope = scope

    @property
    def scope(self):
        r"""Gets the scope of this RetryScopeRequest.

        **参数解释**：需要重试开启的作业类型。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The scope of this RetryScopeRequest.
        :rtype: str
        """
        return self._scope

    @scope.setter
    def scope(self, scope):
        r"""Sets the scope of this RetryScopeRequest.

        **参数解释**：需要重试开启的作业类型。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param scope: The scope of this RetryScopeRequest.
        :type scope: str
        """
        self._scope = scope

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
        if not isinstance(other, RetryScopeRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
