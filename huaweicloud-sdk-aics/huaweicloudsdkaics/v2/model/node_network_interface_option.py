# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeNetworkInterfaceOption:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ipv6_enable': 'bool',
        'security_groups': 'list[str]',
        'subnet_id': 'str',
        'uboe_enable': 'bool'
    }

    attribute_map = {
        'ipv6_enable': 'ipv6_enable',
        'security_groups': 'security_groups',
        'subnet_id': 'subnet_id',
        'uboe_enable': 'uboe_enable'
    }

    def __init__(self, ipv6_enable=None, security_groups=None, subnet_id=None, uboe_enable=None):
        r"""NodeNetworkInterfaceOption

        The model defined in huaweicloud sdk

        :param ipv6_enable: **参数解释**: 是否开启IPv6。 **约束限制**: 不涉及。 **取值范围**:  - true: 开启IPv6。 - false: 不开启IPv6。  **默认取值**: false。 
        :type ipv6_enable: bool
        :param security_groups: **参数解释**: 安全组ID列表。 **约束限制**: 不涉及。 **取值范围**: 安全组数量为0-20。可通过VPC安全组控制台获取。 **默认取值**: 不涉及。 
        :type security_groups: list[str]
        :param subnet_id: **参数解释**: 子网ID。 **约束限制**: 所有的subnet_id需要归属同一个VPC。 **取值范围**: UUID格式。可通过VPC子网控制台获取。 **默认取值**: 不涉及。 
        :type subnet_id: str
        :param uboe_enable: **参数解释**: 是否使能UBoE。如果为true，节点将创建并挂载UBoE高速port。 **约束限制**: 第一个interface（主网卡）无法使能UBoE。 **取值范围**:  - true: 使能UBoE。 - false: 不使能UBoE。  **默认取值**: false。 
        :type uboe_enable: bool
        """
        
        

        self._ipv6_enable = None
        self._security_groups = None
        self._subnet_id = None
        self._uboe_enable = None
        self.discriminator = None

        if ipv6_enable is not None:
            self.ipv6_enable = ipv6_enable
        if security_groups is not None:
            self.security_groups = security_groups
        self.subnet_id = subnet_id
        if uboe_enable is not None:
            self.uboe_enable = uboe_enable

    @property
    def ipv6_enable(self):
        r"""Gets the ipv6_enable of this NodeNetworkInterfaceOption.

        **参数解释**: 是否开启IPv6。 **约束限制**: 不涉及。 **取值范围**:  - true: 开启IPv6。 - false: 不开启IPv6。  **默认取值**: false。 

        :return: The ipv6_enable of this NodeNetworkInterfaceOption.
        :rtype: bool
        """
        return self._ipv6_enable

    @ipv6_enable.setter
    def ipv6_enable(self, ipv6_enable):
        r"""Sets the ipv6_enable of this NodeNetworkInterfaceOption.

        **参数解释**: 是否开启IPv6。 **约束限制**: 不涉及。 **取值范围**:  - true: 开启IPv6。 - false: 不开启IPv6。  **默认取值**: false。 

        :param ipv6_enable: The ipv6_enable of this NodeNetworkInterfaceOption.
        :type ipv6_enable: bool
        """
        self._ipv6_enable = ipv6_enable

    @property
    def security_groups(self):
        r"""Gets the security_groups of this NodeNetworkInterfaceOption.

        **参数解释**: 安全组ID列表。 **约束限制**: 不涉及。 **取值范围**: 安全组数量为0-20。可通过VPC安全组控制台获取。 **默认取值**: 不涉及。 

        :return: The security_groups of this NodeNetworkInterfaceOption.
        :rtype: list[str]
        """
        return self._security_groups

    @security_groups.setter
    def security_groups(self, security_groups):
        r"""Sets the security_groups of this NodeNetworkInterfaceOption.

        **参数解释**: 安全组ID列表。 **约束限制**: 不涉及。 **取值范围**: 安全组数量为0-20。可通过VPC安全组控制台获取。 **默认取值**: 不涉及。 

        :param security_groups: The security_groups of this NodeNetworkInterfaceOption.
        :type security_groups: list[str]
        """
        self._security_groups = security_groups

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this NodeNetworkInterfaceOption.

        **参数解释**: 子网ID。 **约束限制**: 所有的subnet_id需要归属同一个VPC。 **取值范围**: UUID格式。可通过VPC子网控制台获取。 **默认取值**: 不涉及。 

        :return: The subnet_id of this NodeNetworkInterfaceOption.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this NodeNetworkInterfaceOption.

        **参数解释**: 子网ID。 **约束限制**: 所有的subnet_id需要归属同一个VPC。 **取值范围**: UUID格式。可通过VPC子网控制台获取。 **默认取值**: 不涉及。 

        :param subnet_id: The subnet_id of this NodeNetworkInterfaceOption.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def uboe_enable(self):
        r"""Gets the uboe_enable of this NodeNetworkInterfaceOption.

        **参数解释**: 是否使能UBoE。如果为true，节点将创建并挂载UBoE高速port。 **约束限制**: 第一个interface（主网卡）无法使能UBoE。 **取值范围**:  - true: 使能UBoE。 - false: 不使能UBoE。  **默认取值**: false。 

        :return: The uboe_enable of this NodeNetworkInterfaceOption.
        :rtype: bool
        """
        return self._uboe_enable

    @uboe_enable.setter
    def uboe_enable(self, uboe_enable):
        r"""Sets the uboe_enable of this NodeNetworkInterfaceOption.

        **参数解释**: 是否使能UBoE。如果为true，节点将创建并挂载UBoE高速port。 **约束限制**: 第一个interface（主网卡）无法使能UBoE。 **取值范围**:  - true: 使能UBoE。 - false: 不使能UBoE。  **默认取值**: false。 

        :param uboe_enable: The uboe_enable of this NodeNetworkInterfaceOption.
        :type uboe_enable: bool
        """
        self._uboe_enable = uboe_enable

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
        if not isinstance(other, NodeNetworkInterfaceOption):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
