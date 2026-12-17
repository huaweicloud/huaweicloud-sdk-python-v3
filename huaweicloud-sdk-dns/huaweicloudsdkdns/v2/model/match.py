# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Match:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'key': 'str',
        'value': 'str'
    }

    attribute_map = {
        'key': 'key',
        'value': 'value'
    }

    def __init__(self, key=None, value=None):
        r"""Match

        The model defined in huaweicloud sdk

        :param key: **参数解释：** 搜索条件的字段名称，用于指定按哪个字段进行搜索匹配。 **约束限制：** 不涉及。 **取值范围：** - resource_name：资源名称，按资源名称进行搜索匹配。  **默认取值：** 不涉及。
        :type key: str
        :param value: **参数解释：** 搜索条件的字段值，用于匹配资源的对应字段内容。 **约束限制：** 不涉及。 **取值范围：** 每个值最大长度255个unicode字符。 **默认取值：** 不涉及。
        :type value: str
        """
        
        

        self._key = None
        self._value = None
        self.discriminator = None

        self.key = key
        if value is not None:
            self.value = value

    @property
    def key(self):
        r"""Gets the key of this Match.

        **参数解释：** 搜索条件的字段名称，用于指定按哪个字段进行搜索匹配。 **约束限制：** 不涉及。 **取值范围：** - resource_name：资源名称，按资源名称进行搜索匹配。  **默认取值：** 不涉及。

        :return: The key of this Match.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this Match.

        **参数解释：** 搜索条件的字段名称，用于指定按哪个字段进行搜索匹配。 **约束限制：** 不涉及。 **取值范围：** - resource_name：资源名称，按资源名称进行搜索匹配。  **默认取值：** 不涉及。

        :param key: The key of this Match.
        :type key: str
        """
        self._key = key

    @property
    def value(self):
        r"""Gets the value of this Match.

        **参数解释：** 搜索条件的字段值，用于匹配资源的对应字段内容。 **约束限制：** 不涉及。 **取值范围：** 每个值最大长度255个unicode字符。 **默认取值：** 不涉及。

        :return: The value of this Match.
        :rtype: str
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this Match.

        **参数解释：** 搜索条件的字段值，用于匹配资源的对应字段内容。 **约束限制：** 不涉及。 **取值范围：** 每个值最大长度255个unicode字符。 **默认取值：** 不涉及。

        :param value: The value of this Match.
        :type value: str
        """
        self._value = value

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
        if not isinstance(other, Match):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
