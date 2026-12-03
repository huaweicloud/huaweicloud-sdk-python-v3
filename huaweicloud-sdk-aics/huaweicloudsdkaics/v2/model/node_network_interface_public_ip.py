# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeNetworkInterfacePublicIp:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'ip_address': 'str'
    }

    attribute_map = {
        'id': 'id',
        'ip_address': 'ip_address'
    }

    def __init__(self, id=None, ip_address=None):
        r"""NodeNetworkInterfacePublicIp

        The model defined in huaweicloud sdk

        :param id: **参数解释** : 弹性公网IP ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type id: str
        :param ip_address: **参数解释** : 弹性公网IP地址。 **取值范围** : 长度1-128。 
        :type ip_address: str
        """
        
        

        self._id = None
        self._ip_address = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if ip_address is not None:
            self.ip_address = ip_address

    @property
    def id(self):
        r"""Gets the id of this NodeNetworkInterfacePublicIp.

        **参数解释** : 弹性公网IP ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The id of this NodeNetworkInterfacePublicIp.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this NodeNetworkInterfacePublicIp.

        **参数解释** : 弹性公网IP ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param id: The id of this NodeNetworkInterfacePublicIp.
        :type id: str
        """
        self._id = id

    @property
    def ip_address(self):
        r"""Gets the ip_address of this NodeNetworkInterfacePublicIp.

        **参数解释** : 弹性公网IP地址。 **取值范围** : 长度1-128。 

        :return: The ip_address of this NodeNetworkInterfacePublicIp.
        :rtype: str
        """
        return self._ip_address

    @ip_address.setter
    def ip_address(self, ip_address):
        r"""Sets the ip_address of this NodeNetworkInterfacePublicIp.

        **参数解释** : 弹性公网IP地址。 **取值范围** : 长度1-128。 

        :param ip_address: The ip_address of this NodeNetworkInterfacePublicIp.
        :type ip_address: str
        """
        self._ip_address = ip_address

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
        if not isinstance(other, NodeNetworkInterfacePublicIp):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
