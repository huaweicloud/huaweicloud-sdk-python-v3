# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeNetworkInterface:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'vpc_id': 'str',
        'subnet_id': 'str',
        'port_id': 'str',
        'is_primary': 'bool',
        'uboe_enable': 'bool',
        'public_ip': 'NodeNetworkInterfacePublicIp'
    }

    attribute_map = {
        'vpc_id': 'vpc_id',
        'subnet_id': 'subnet_id',
        'port_id': 'port_id',
        'is_primary': 'is_primary',
        'uboe_enable': 'uboe_enable',
        'public_ip': 'public_ip'
    }

    def __init__(self, vpc_id=None, subnet_id=None, port_id=None, is_primary=None, uboe_enable=None, public_ip=None):
        r"""NodeNetworkInterface

        The model defined in huaweicloud sdk

        :param vpc_id: **参数解释** : 服务器所在虚拟私有云ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type vpc_id: str
        :param subnet_id: **参数解释** : 子网ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type subnet_id: str
        :param port_id: **参数解释** : 网卡ID。 **取值范围** : 长度1-128。 
        :type port_id: str
        :param is_primary: **参数解释** : 是否主网卡。 **取值范围** :  - true - false 
        :type is_primary: bool
        :param uboe_enable: **参数解释** : 是否启用UBoE。 **取值范围** :  - true - false 
        :type uboe_enable: bool
        :param public_ip: 
        :type public_ip: :class:`huaweicloudsdkaics.v2.NodeNetworkInterfacePublicIp`
        """
        
        

        self._vpc_id = None
        self._subnet_id = None
        self._port_id = None
        self._is_primary = None
        self._uboe_enable = None
        self._public_ip = None
        self.discriminator = None

        if vpc_id is not None:
            self.vpc_id = vpc_id
        if subnet_id is not None:
            self.subnet_id = subnet_id
        if port_id is not None:
            self.port_id = port_id
        if is_primary is not None:
            self.is_primary = is_primary
        if uboe_enable is not None:
            self.uboe_enable = uboe_enable
        if public_ip is not None:
            self.public_ip = public_ip

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this NodeNetworkInterface.

        **参数解释** : 服务器所在虚拟私有云ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The vpc_id of this NodeNetworkInterface.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this NodeNetworkInterface.

        **参数解释** : 服务器所在虚拟私有云ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param vpc_id: The vpc_id of this NodeNetworkInterface.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this NodeNetworkInterface.

        **参数解释** : 子网ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The subnet_id of this NodeNetworkInterface.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this NodeNetworkInterface.

        **参数解释** : 子网ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param subnet_id: The subnet_id of this NodeNetworkInterface.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def port_id(self):
        r"""Gets the port_id of this NodeNetworkInterface.

        **参数解释** : 网卡ID。 **取值范围** : 长度1-128。 

        :return: The port_id of this NodeNetworkInterface.
        :rtype: str
        """
        return self._port_id

    @port_id.setter
    def port_id(self, port_id):
        r"""Sets the port_id of this NodeNetworkInterface.

        **参数解释** : 网卡ID。 **取值范围** : 长度1-128。 

        :param port_id: The port_id of this NodeNetworkInterface.
        :type port_id: str
        """
        self._port_id = port_id

    @property
    def is_primary(self):
        r"""Gets the is_primary of this NodeNetworkInterface.

        **参数解释** : 是否主网卡。 **取值范围** :  - true - false 

        :return: The is_primary of this NodeNetworkInterface.
        :rtype: bool
        """
        return self._is_primary

    @is_primary.setter
    def is_primary(self, is_primary):
        r"""Sets the is_primary of this NodeNetworkInterface.

        **参数解释** : 是否主网卡。 **取值范围** :  - true - false 

        :param is_primary: The is_primary of this NodeNetworkInterface.
        :type is_primary: bool
        """
        self._is_primary = is_primary

    @property
    def uboe_enable(self):
        r"""Gets the uboe_enable of this NodeNetworkInterface.

        **参数解释** : 是否启用UBoE。 **取值范围** :  - true - false 

        :return: The uboe_enable of this NodeNetworkInterface.
        :rtype: bool
        """
        return self._uboe_enable

    @uboe_enable.setter
    def uboe_enable(self, uboe_enable):
        r"""Sets the uboe_enable of this NodeNetworkInterface.

        **参数解释** : 是否启用UBoE。 **取值范围** :  - true - false 

        :param uboe_enable: The uboe_enable of this NodeNetworkInterface.
        :type uboe_enable: bool
        """
        self._uboe_enable = uboe_enable

    @property
    def public_ip(self):
        r"""Gets the public_ip of this NodeNetworkInterface.

        :return: The public_ip of this NodeNetworkInterface.
        :rtype: :class:`huaweicloudsdkaics.v2.NodeNetworkInterfacePublicIp`
        """
        return self._public_ip

    @public_ip.setter
    def public_ip(self, public_ip):
        r"""Sets the public_ip of this NodeNetworkInterface.

        :param public_ip: The public_ip of this NodeNetworkInterface.
        :type public_ip: :class:`huaweicloudsdkaics.v2.NodeNetworkInterfacePublicIp`
        """
        self._public_ip = public_ip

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
        if not isinstance(other, NodeNetworkInterface):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
