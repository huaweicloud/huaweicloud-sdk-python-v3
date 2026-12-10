# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RootCaCertificate:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str'
    }

    attribute_map = {
        'name': 'name'
    }

    def __init__(self, name=None):
        r"""RootCaCertificate

        The model defined in huaweicloud sdk

        :param name: **参数解释：** 凭据名称（对应 CSMS 的 secret_name）。 **约束限制：** 不涉及。 **取值范围：** 需要满足正则表达式：^[a-zA-Z0-9_-]{1,64}$ **默认取值：** 不涉及。
        :type name: str
        """
        
        

        self._name = None
        self.discriminator = None

        self.name = name

    @property
    def name(self):
        r"""Gets the name of this RootCaCertificate.

        **参数解释：** 凭据名称（对应 CSMS 的 secret_name）。 **约束限制：** 不涉及。 **取值范围：** 需要满足正则表达式：^[a-zA-Z0-9_-]{1,64}$ **默认取值：** 不涉及。

        :return: The name of this RootCaCertificate.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this RootCaCertificate.

        **参数解释：** 凭据名称（对应 CSMS 的 secret_name）。 **约束限制：** 不涉及。 **取值范围：** 需要满足正则表达式：^[a-zA-Z0-9_-]{1,64}$ **默认取值：** 不涉及。

        :param name: The name of this RootCaCertificate.
        :type name: str
        """
        self._name = name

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
        if not isinstance(other, RootCaCertificate):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
