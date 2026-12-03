# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class InterfaceAttachRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'port_id': 'str',
        'port_name': 'str',
        'subnet_id': 'str',
        'ip_address': 'str',
        'security_groups': 'list[str]',
        'uboe_enable': 'bool'
    }

    attribute_map = {
        'port_id': 'port_id',
        'port_name': 'port_name',
        'subnet_id': 'subnet_id',
        'ip_address': 'ip_address',
        'security_groups': 'security_groups',
        'uboe_enable': 'uboe_enable'
    }

    def __init__(self, port_id=None, port_name=None, subnet_id=None, ip_address=None, security_groups=None, uboe_enable=None):
        r"""InterfaceAttachRequestBody

        The model defined in huaweicloud sdk

        :param port_id: **参数解释** : 网卡ID（预先创建的port）。 **约束限制** : 与模式二互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 
        :type port_id: str
        :param port_name: **参数解释** : 网卡名称。 **约束限制** : 与模式一互斥。 **取值范围** : 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值** : 不涉及。 
        :type port_name: str
        :param subnet_id: **参数解释** : 子网ID，指定创建port所在的子网。 **约束限制** : 与模式一互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 
        :type subnet_id: str
        :param ip_address: **参数解释** : 指定的IP地址，不指定时由系统自动分配。 **约束限制** : 与模式一互斥。IPv4或IPv6地址；空串或不传时由系统自动分配，格式由服务端校验。 **取值范围** : 仅允许十六进制数字、冒号和点组成的IP字面量，长度不超过45。 **默认取值** : 不涉及。 
        :type ip_address: str
        :param security_groups: **参数解释** : 安全组ID列表。 **约束限制** : 最多100个，与模式一互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type security_groups: list[str]
        :param uboe_enable: **参数解释** : 是否启用UBoE。 **约束限制** : 与port_id互斥。 **取值范围** :  - true - false - \&quot;True\&quot; - \&quot;False\&quot; - \&quot;true\&quot; - \&quot;false\&quot; - \&quot;TRUE\&quot; - \&quot;FALSE\&quot;  **默认取值** : 不涉及。 
        :type uboe_enable: bool
        """
        
        

        self._port_id = None
        self._port_name = None
        self._subnet_id = None
        self._ip_address = None
        self._security_groups = None
        self._uboe_enable = None
        self.discriminator = None

        if port_id is not None:
            self.port_id = port_id
        if port_name is not None:
            self.port_name = port_name
        if subnet_id is not None:
            self.subnet_id = subnet_id
        if ip_address is not None:
            self.ip_address = ip_address
        if security_groups is not None:
            self.security_groups = security_groups
        if uboe_enable is not None:
            self.uboe_enable = uboe_enable

    @property
    def port_id(self):
        r"""Gets the port_id of this InterfaceAttachRequestBody.

        **参数解释** : 网卡ID（预先创建的port）。 **约束限制** : 与模式二互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :return: The port_id of this InterfaceAttachRequestBody.
        :rtype: str
        """
        return self._port_id

    @port_id.setter
    def port_id(self, port_id):
        r"""Sets the port_id of this InterfaceAttachRequestBody.

        **参数解释** : 网卡ID（预先创建的port）。 **约束限制** : 与模式二互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :param port_id: The port_id of this InterfaceAttachRequestBody.
        :type port_id: str
        """
        self._port_id = port_id

    @property
    def port_name(self):
        r"""Gets the port_name of this InterfaceAttachRequestBody.

        **参数解释** : 网卡名称。 **约束限制** : 与模式一互斥。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :return: The port_name of this InterfaceAttachRequestBody.
        :rtype: str
        """
        return self._port_name

    @port_name.setter
    def port_name(self, port_name):
        r"""Sets the port_name of this InterfaceAttachRequestBody.

        **参数解释** : 网卡名称。 **约束限制** : 与模式一互斥。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :param port_name: The port_name of this InterfaceAttachRequestBody.
        :type port_name: str
        """
        self._port_name = port_name

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this InterfaceAttachRequestBody.

        **参数解释** : 子网ID，指定创建port所在的子网。 **约束限制** : 与模式一互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :return: The subnet_id of this InterfaceAttachRequestBody.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this InterfaceAttachRequestBody.

        **参数解释** : 子网ID，指定创建port所在的子网。 **约束限制** : 与模式一互斥。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :param subnet_id: The subnet_id of this InterfaceAttachRequestBody.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def ip_address(self):
        r"""Gets the ip_address of this InterfaceAttachRequestBody.

        **参数解释** : 指定的IP地址，不指定时由系统自动分配。 **约束限制** : 与模式一互斥。IPv4或IPv6地址；空串或不传时由系统自动分配，格式由服务端校验。 **取值范围** : 仅允许十六进制数字、冒号和点组成的IP字面量，长度不超过45。 **默认取值** : 不涉及。 

        :return: The ip_address of this InterfaceAttachRequestBody.
        :rtype: str
        """
        return self._ip_address

    @ip_address.setter
    def ip_address(self, ip_address):
        r"""Sets the ip_address of this InterfaceAttachRequestBody.

        **参数解释** : 指定的IP地址，不指定时由系统自动分配。 **约束限制** : 与模式一互斥。IPv4或IPv6地址；空串或不传时由系统自动分配，格式由服务端校验。 **取值范围** : 仅允许十六进制数字、冒号和点组成的IP字面量，长度不超过45。 **默认取值** : 不涉及。 

        :param ip_address: The ip_address of this InterfaceAttachRequestBody.
        :type ip_address: str
        """
        self._ip_address = ip_address

    @property
    def security_groups(self):
        r"""Gets the security_groups of this InterfaceAttachRequestBody.

        **参数解释** : 安全组ID列表。 **约束限制** : 最多100个，与模式一互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The security_groups of this InterfaceAttachRequestBody.
        :rtype: list[str]
        """
        return self._security_groups

    @security_groups.setter
    def security_groups(self, security_groups):
        r"""Sets the security_groups of this InterfaceAttachRequestBody.

        **参数解释** : 安全组ID列表。 **约束限制** : 最多100个，与模式一互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param security_groups: The security_groups of this InterfaceAttachRequestBody.
        :type security_groups: list[str]
        """
        self._security_groups = security_groups

    @property
    def uboe_enable(self):
        r"""Gets the uboe_enable of this InterfaceAttachRequestBody.

        **参数解释** : 是否启用UBoE。 **约束限制** : 与port_id互斥。 **取值范围** :  - true - false - \"True\" - \"False\" - \"true\" - \"false\" - \"TRUE\" - \"FALSE\"  **默认取值** : 不涉及。 

        :return: The uboe_enable of this InterfaceAttachRequestBody.
        :rtype: bool
        """
        return self._uboe_enable

    @uboe_enable.setter
    def uboe_enable(self, uboe_enable):
        r"""Sets the uboe_enable of this InterfaceAttachRequestBody.

        **参数解释** : 是否启用UBoE。 **约束限制** : 与port_id互斥。 **取值范围** :  - true - false - \"True\" - \"False\" - \"true\" - \"false\" - \"TRUE\" - \"FALSE\"  **默认取值** : 不涉及。 

        :param uboe_enable: The uboe_enable of this InterfaceAttachRequestBody.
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
        if not isinstance(other, InterfaceAttachRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
