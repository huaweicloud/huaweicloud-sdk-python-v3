# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreSpaceTagForPostTMS:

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
        r"""CoreSpaceTagForPostTMS

        The model defined in huaweicloud sdk

        :param key: **参数解释：**  标签键。 **约束限制**: 不涉及。 **取值范围：** 长度1-128个unicode字符，key不能为空或空字符串，不能为空格。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / &#x3D; + - @。 **默认取值：** 不涉及。 
        :type key: str
        :param value: **参数解释：**  标签值。 **约束限制**: 不涉及。 **取值范围：** 长度0-255个unicode字符。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / &#x3D; + - @。 **默认取值：** 不涉及。 
        :type value: str
        """
        
        

        self._key = None
        self._value = None
        self.discriminator = None

        self.key = key
        self.value = value

    @property
    def key(self):
        r"""Gets the key of this CoreSpaceTagForPostTMS.

        **参数解释：**  标签键。 **约束限制**: 不涉及。 **取值范围：** 长度1-128个unicode字符，key不能为空或空字符串，不能为空格。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / = + - @。 **默认取值：** 不涉及。 

        :return: The key of this CoreSpaceTagForPostTMS.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this CoreSpaceTagForPostTMS.

        **参数解释：**  标签键。 **约束限制**: 不涉及。 **取值范围：** 长度1-128个unicode字符，key不能为空或空字符串，不能为空格。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / = + - @。 **默认取值：** 不涉及。 

        :param key: The key of this CoreSpaceTagForPostTMS.
        :type key: str
        """
        self._key = key

    @property
    def value(self):
        r"""Gets the value of this CoreSpaceTagForPostTMS.

        **参数解释：**  标签值。 **约束限制**: 不涉及。 **取值范围：** 长度0-255个unicode字符。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / = + - @。 **默认取值：** 不涉及。 

        :return: The value of this CoreSpaceTagForPostTMS.
        :rtype: str
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this CoreSpaceTagForPostTMS.

        **参数解释：**  标签值。 **约束限制**: 不涉及。 **取值范围：** 长度0-255个unicode字符。可用UTF-8格式表示的字母（包含中文、西班牙语、葡语等）、数字和空格，以及以下字符：_ . : / = + - @。 **默认取值：** 不涉及。 

        :param value: The value of this CoreSpaceTagForPostTMS.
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
        if not isinstance(other, CoreSpaceTagForPostTMS):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
