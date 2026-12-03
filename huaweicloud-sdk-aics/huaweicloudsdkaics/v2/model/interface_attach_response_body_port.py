# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class InterfaceAttachResponseBodyPort:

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
        'port_status': 'str',
        'subnet_id': 'str'
    }

    attribute_map = {
        'port_id': 'port_id',
        'port_status': 'port_status',
        'subnet_id': 'subnet_id'
    }

    def __init__(self, port_id=None, port_status=None, subnet_id=None):
        r"""InterfaceAttachResponseBodyPort

        The model defined in huaweicloud sdk

        :param port_id: **参数解释** : 网卡ID。 **取值范围** : 不涉及。 
        :type port_id: str
        :param port_status: **参数解释**: 网卡状态。 **取值范围**:  - ACTIVE：网卡状态正常。 - INACTIVE：网卡状态异常。 
        :type port_status: str
        :param subnet_id: **参数解释** : 子网ID。 **取值范围** : 不涉及。 
        :type subnet_id: str
        """
        
        

        self._port_id = None
        self._port_status = None
        self._subnet_id = None
        self.discriminator = None

        if port_id is not None:
            self.port_id = port_id
        if port_status is not None:
            self.port_status = port_status
        if subnet_id is not None:
            self.subnet_id = subnet_id

    @property
    def port_id(self):
        r"""Gets the port_id of this InterfaceAttachResponseBodyPort.

        **参数解释** : 网卡ID。 **取值范围** : 不涉及。 

        :return: The port_id of this InterfaceAttachResponseBodyPort.
        :rtype: str
        """
        return self._port_id

    @port_id.setter
    def port_id(self, port_id):
        r"""Sets the port_id of this InterfaceAttachResponseBodyPort.

        **参数解释** : 网卡ID。 **取值范围** : 不涉及。 

        :param port_id: The port_id of this InterfaceAttachResponseBodyPort.
        :type port_id: str
        """
        self._port_id = port_id

    @property
    def port_status(self):
        r"""Gets the port_status of this InterfaceAttachResponseBodyPort.

        **参数解释**: 网卡状态。 **取值范围**:  - ACTIVE：网卡状态正常。 - INACTIVE：网卡状态异常。 

        :return: The port_status of this InterfaceAttachResponseBodyPort.
        :rtype: str
        """
        return self._port_status

    @port_status.setter
    def port_status(self, port_status):
        r"""Sets the port_status of this InterfaceAttachResponseBodyPort.

        **参数解释**: 网卡状态。 **取值范围**:  - ACTIVE：网卡状态正常。 - INACTIVE：网卡状态异常。 

        :param port_status: The port_status of this InterfaceAttachResponseBodyPort.
        :type port_status: str
        """
        self._port_status = port_status

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this InterfaceAttachResponseBodyPort.

        **参数解释** : 子网ID。 **取值范围** : 不涉及。 

        :return: The subnet_id of this InterfaceAttachResponseBodyPort.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this InterfaceAttachResponseBodyPort.

        **参数解释** : 子网ID。 **取值范围** : 不涉及。 

        :param subnet_id: The subnet_id of this InterfaceAttachResponseBodyPort.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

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
        if not isinstance(other, InterfaceAttachResponseBodyPort):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
