# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NsRecords:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hostname': 'str',
        'address': 'str',
        'priority': 'int'
    }

    attribute_map = {
        'hostname': 'hostname',
        'address': 'address',
        'priority': 'priority'
    }

    def __init__(self, hostname=None, address=None, priority=None):
        r"""NsRecords

        The model defined in huaweicloud sdk

        :param hostname: **参数解释：** 主机名。当为内网名称服务器时，此值为空。 **取值范围：** 不涉及。
        :type hostname: str
        :param address: **参数解释：** 名称服务器地址。当为公网名称服务器时，此值为空。 **取值范围：** 不涉及。
        :type address: str
        :param priority: **参数解释：** 优先级。示例：如果priority的值为「1」，表示会第一个采用该域名服务器进行解析。 **取值范围：** 不涉及。
        :type priority: int
        """
        
        

        self._hostname = None
        self._address = None
        self._priority = None
        self.discriminator = None

        if hostname is not None:
            self.hostname = hostname
        if address is not None:
            self.address = address
        if priority is not None:
            self.priority = priority

    @property
    def hostname(self):
        r"""Gets the hostname of this NsRecords.

        **参数解释：** 主机名。当为内网名称服务器时，此值为空。 **取值范围：** 不涉及。

        :return: The hostname of this NsRecords.
        :rtype: str
        """
        return self._hostname

    @hostname.setter
    def hostname(self, hostname):
        r"""Sets the hostname of this NsRecords.

        **参数解释：** 主机名。当为内网名称服务器时，此值为空。 **取值范围：** 不涉及。

        :param hostname: The hostname of this NsRecords.
        :type hostname: str
        """
        self._hostname = hostname

    @property
    def address(self):
        r"""Gets the address of this NsRecords.

        **参数解释：** 名称服务器地址。当为公网名称服务器时，此值为空。 **取值范围：** 不涉及。

        :return: The address of this NsRecords.
        :rtype: str
        """
        return self._address

    @address.setter
    def address(self, address):
        r"""Sets the address of this NsRecords.

        **参数解释：** 名称服务器地址。当为公网名称服务器时，此值为空。 **取值范围：** 不涉及。

        :param address: The address of this NsRecords.
        :type address: str
        """
        self._address = address

    @property
    def priority(self):
        r"""Gets the priority of this NsRecords.

        **参数解释：** 优先级。示例：如果priority的值为「1」，表示会第一个采用该域名服务器进行解析。 **取值范围：** 不涉及。

        :return: The priority of this NsRecords.
        :rtype: int
        """
        return self._priority

    @priority.setter
    def priority(self, priority):
        r"""Sets the priority of this NsRecords.

        **参数解释：** 优先级。示例：如果priority的值为「1」，表示会第一个采用该域名服务器进行解析。 **取值范围：** 不涉及。

        :param priority: The priority of this NsRecords.
        :type priority: int
        """
        self._priority = priority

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
        if not isinstance(other, NsRecords):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
