# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SubnetStatus:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cidr': 'str',
        'name': 'str',
        'type': 'str',
        'remark': 'str',
        'network_id': 'str',
        'state': 'str',
        'message': 'str'
    }

    attribute_map = {
        'cidr': 'cidr',
        'name': 'name',
        'type': 'type',
        'remark': 'remark',
        'network_id': 'networkId',
        'state': 'state',
        'message': 'message'
    }

    def __init__(self, cidr=None, name=None, type=None, remark=None, network_id=None, state=None, message=None):
        r"""SubnetStatus

        The model defined in huaweicloud sdk

        :param cidr: **参数解释**：子网的cidr。 **取值范围**：不涉及。
        :type cidr: str
        :param name: **参数解释**：子网的名称。 **取值范围**：不涉及。
        :type name: str
        :param type: **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网
        :type type: str
        :param remark: **参数解释**：子网的备注信息。 **取值范围**：不涉及。
        :type remark: str
        :param network_id: **参数解释**：子网对应的network ID，取值可用于查询网络可用IP数量（network_id参数）。 **取值范围**：不涉及。
        :type network_id: str
        :param state: **参数解释**：子网的当前状态。 **取值范围**：可选值如下： - Creating：子网创建中 - Active：子网正常 - Abnormal：子网不正常
        :type state: str
        :param message: **参数解释**：子网状态异常时的原因描述。 **取值范围**：不涉及。
        :type message: str
        """
        
        

        self._cidr = None
        self._name = None
        self._type = None
        self._remark = None
        self._network_id = None
        self._state = None
        self._message = None
        self.discriminator = None

        self.cidr = cidr
        self.name = name
        if type is not None:
            self.type = type
        if remark is not None:
            self.remark = remark
        if network_id is not None:
            self.network_id = network_id
        self.state = state
        if message is not None:
            self.message = message

    @property
    def cidr(self):
        r"""Gets the cidr of this SubnetStatus.

        **参数解释**：子网的cidr。 **取值范围**：不涉及。

        :return: The cidr of this SubnetStatus.
        :rtype: str
        """
        return self._cidr

    @cidr.setter
    def cidr(self, cidr):
        r"""Sets the cidr of this SubnetStatus.

        **参数解释**：子网的cidr。 **取值范围**：不涉及。

        :param cidr: The cidr of this SubnetStatus.
        :type cidr: str
        """
        self._cidr = cidr

    @property
    def name(self):
        r"""Gets the name of this SubnetStatus.

        **参数解释**：子网的名称。 **取值范围**：不涉及。

        :return: The name of this SubnetStatus.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this SubnetStatus.

        **参数解释**：子网的名称。 **取值范围**：不涉及。

        :param name: The name of this SubnetStatus.
        :type name: str
        """
        self._name = name

    @property
    def type(self):
        r"""Gets the type of this SubnetStatus.

        **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网

        :return: The type of this SubnetStatus.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this SubnetStatus.

        **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网

        :param type: The type of this SubnetStatus.
        :type type: str
        """
        self._type = type

    @property
    def remark(self):
        r"""Gets the remark of this SubnetStatus.

        **参数解释**：子网的备注信息。 **取值范围**：不涉及。

        :return: The remark of this SubnetStatus.
        :rtype: str
        """
        return self._remark

    @remark.setter
    def remark(self, remark):
        r"""Sets the remark of this SubnetStatus.

        **参数解释**：子网的备注信息。 **取值范围**：不涉及。

        :param remark: The remark of this SubnetStatus.
        :type remark: str
        """
        self._remark = remark

    @property
    def network_id(self):
        r"""Gets the network_id of this SubnetStatus.

        **参数解释**：子网对应的network ID，取值可用于查询网络可用IP数量（network_id参数）。 **取值范围**：不涉及。

        :return: The network_id of this SubnetStatus.
        :rtype: str
        """
        return self._network_id

    @network_id.setter
    def network_id(self, network_id):
        r"""Sets the network_id of this SubnetStatus.

        **参数解释**：子网对应的network ID，取值可用于查询网络可用IP数量（network_id参数）。 **取值范围**：不涉及。

        :param network_id: The network_id of this SubnetStatus.
        :type network_id: str
        """
        self._network_id = network_id

    @property
    def state(self):
        r"""Gets the state of this SubnetStatus.

        **参数解释**：子网的当前状态。 **取值范围**：可选值如下： - Creating：子网创建中 - Active：子网正常 - Abnormal：子网不正常

        :return: The state of this SubnetStatus.
        :rtype: str
        """
        return self._state

    @state.setter
    def state(self, state):
        r"""Sets the state of this SubnetStatus.

        **参数解释**：子网的当前状态。 **取值范围**：可选值如下： - Creating：子网创建中 - Active：子网正常 - Abnormal：子网不正常

        :param state: The state of this SubnetStatus.
        :type state: str
        """
        self._state = state

    @property
    def message(self):
        r"""Gets the message of this SubnetStatus.

        **参数解释**：子网状态异常时的原因描述。 **取值范围**：不涉及。

        :return: The message of this SubnetStatus.
        :rtype: str
        """
        return self._message

    @message.setter
    def message(self, message):
        r"""Sets the message of this SubnetStatus.

        **参数解释**：子网状态异常时的原因描述。 **取值范围**：不涉及。

        :param message: The message of this SubnetStatus.
        :type message: str
        """
        self._message = message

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
        if not isinstance(other, SubnetStatus):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
