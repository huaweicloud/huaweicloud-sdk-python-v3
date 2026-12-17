# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Nics:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'net_id': 'str',
        'security_group_id': 'str'
    }

    attribute_map = {
        'net_id': 'net_id',
        'security_group_id': 'security_group_id'
    }

    def __init__(self, net_id=None, security_group_id=None):
        r"""Nics

        The model defined in huaweicloud sdk

        :param net_id: **参数解释**：子网ID。 **约束限制**：必选，不允许空白；须为 UUID，且子网 CIDR 需落在所选 VPC 内。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。
        :type net_id: str
        :param security_group_id: **参数解释**：安全组ID。 **约束限制**：必选，不允许空白；须为 UUID。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。
        :type security_group_id: str
        """
        
        

        self._net_id = None
        self._security_group_id = None
        self.discriminator = None

        self.net_id = net_id
        self.security_group_id = security_group_id

    @property
    def net_id(self):
        r"""Gets the net_id of this Nics.

        **参数解释**：子网ID。 **约束限制**：必选，不允许空白；须为 UUID，且子网 CIDR 需落在所选 VPC 内。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :return: The net_id of this Nics.
        :rtype: str
        """
        return self._net_id

    @net_id.setter
    def net_id(self, net_id):
        r"""Sets the net_id of this Nics.

        **参数解释**：子网ID。 **约束限制**：必选，不允许空白；须为 UUID，且子网 CIDR 需落在所选 VPC 内。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :param net_id: The net_id of this Nics.
        :type net_id: str
        """
        self._net_id = net_id

    @property
    def security_group_id(self):
        r"""Gets the security_group_id of this Nics.

        **参数解释**：安全组ID。 **约束限制**：必选，不允许空白；须为 UUID。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :return: The security_group_id of this Nics.
        :rtype: str
        """
        return self._security_group_id

    @security_group_id.setter
    def security_group_id(self, security_group_id):
        r"""Sets the security_group_id of this Nics.

        **参数解释**：安全组ID。 **约束限制**：必选，不允许空白；须为 UUID。 **取值范围**：UUID 字符串。 **默认取值**：不涉及。

        :param security_group_id: The security_group_id of this Nics.
        :type security_group_id: str
        """
        self._security_group_id = security_group_id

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
        if not isinstance(other, Nics):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
