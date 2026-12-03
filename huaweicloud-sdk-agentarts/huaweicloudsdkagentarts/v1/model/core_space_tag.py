# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreSpaceTag:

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
        r"""CoreSpaceTag

        The model defined in huaweicloud sdk

        :param key: **参数解释：** 标签键，用于标识标签的名称，最大长度128字符，不允许为空。 **约束限制：** 不允许为空；不能以空格开头或结尾；不能以“_sys_”开头。可用 UTF-8 格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符： _ . : / &#x3D; + - @。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type key: str
        :param value: **参数解释：** 标签值，用于配合标签键标识标签的具体内容，最大长度255字符，可以为空。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type value: str
        """
        
        

        self._key = None
        self._value = None
        self.discriminator = None

        self.key = key
        self.value = value

    @property
    def key(self):
        r"""Gets the key of this CoreSpaceTag.

        **参数解释：** 标签键，用于标识标签的名称，最大长度128字符，不允许为空。 **约束限制：** 不允许为空；不能以空格开头或结尾；不能以“_sys_”开头。可用 UTF-8 格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符： _ . : / = + - @。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The key of this CoreSpaceTag.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this CoreSpaceTag.

        **参数解释：** 标签键，用于标识标签的名称，最大长度128字符，不允许为空。 **约束限制：** 不允许为空；不能以空格开头或结尾；不能以“_sys_”开头。可用 UTF-8 格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符： _ . : / = + - @。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param key: The key of this CoreSpaceTag.
        :type key: str
        """
        self._key = key

    @property
    def value(self):
        r"""Gets the value of this CoreSpaceTag.

        **参数解释：** 标签值，用于配合标签键标识标签的具体内容，最大长度255字符，可以为空。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The value of this CoreSpaceTag.
        :rtype: str
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this CoreSpaceTag.

        **参数解释：** 标签值，用于配合标签键标识标签的具体内容，最大长度255字符，可以为空。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param value: The value of this CoreSpaceTag.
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
        if not isinstance(other, CoreSpaceTag):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
