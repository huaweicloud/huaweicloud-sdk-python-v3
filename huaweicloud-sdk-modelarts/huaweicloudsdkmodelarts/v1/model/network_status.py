# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NetworkStatus:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'phase': 'str',
        'message': 'str',
        'ipv6enable': 'bool',
        'vpc_id': 'str',
        'extend_cidrs': 'list[str]',
        'subnets': 'list[SubnetStatus]',
        'express_gateway': 'ExpressGatewayStatus',
        'connection_status': 'NetworkConnectionStatus'
    }

    attribute_map = {
        'phase': 'phase',
        'message': 'message',
        'ipv6enable': 'ipv6enable',
        'vpc_id': 'vpcId',
        'extend_cidrs': 'extendCidrs',
        'subnets': 'subnets',
        'express_gateway': 'expressGateway',
        'connection_status': 'connectionStatus'
    }

    def __init__(self, phase=None, message=None, ipv6enable=None, vpc_id=None, extend_cidrs=None, subnets=None, express_gateway=None, connection_status=None):
        r"""NetworkStatus

        The model defined in huaweicloud sdk

        :param phase: **参数解释**：网络资源的当前状态。 **取值范围**：可选值如下： - Creating：网络创建中。 - Active：网络正常。 - Abnormal：网络异常。
        :type phase: str
        :param message: **参数解释**：网络异常原因的描述信息。 **取值范围**：不涉及。
        :type message: str
        :param ipv6enable: **参数解释**：网络是否已启用ipv6。 **取值范围**：不涉及。
        :type ipv6enable: bool
        :param vpc_id: **参数解释**：网络对应的VPC ID。 **取值范围**：不涉及。
        :type vpc_id: str
        :param extend_cidrs: **参数解释**：已添加的扩展网段列表。 **取值范围**：不涉及。
        :type extend_cidrs: list[str]
        :param subnets: **参数解释**：网络中子网的状态信息列表。
        :type subnets: list[:class:`huaweicloudsdkmodelarts.v1.SubnetStatus`]
        :param express_gateway: 
        :type express_gateway: :class:`huaweicloudsdkmodelarts.v1.ExpressGatewayStatus`
        :param connection_status: 
        :type connection_status: :class:`huaweicloudsdkmodelarts.v1.NetworkConnectionStatus`
        """
        
        

        self._phase = None
        self._message = None
        self._ipv6enable = None
        self._vpc_id = None
        self._extend_cidrs = None
        self._subnets = None
        self._express_gateway = None
        self._connection_status = None
        self.discriminator = None

        self.phase = phase
        if message is not None:
            self.message = message
        if ipv6enable is not None:
            self.ipv6enable = ipv6enable
        if vpc_id is not None:
            self.vpc_id = vpc_id
        if extend_cidrs is not None:
            self.extend_cidrs = extend_cidrs
        if subnets is not None:
            self.subnets = subnets
        if express_gateway is not None:
            self.express_gateway = express_gateway
        if connection_status is not None:
            self.connection_status = connection_status

    @property
    def phase(self):
        r"""Gets the phase of this NetworkStatus.

        **参数解释**：网络资源的当前状态。 **取值范围**：可选值如下： - Creating：网络创建中。 - Active：网络正常。 - Abnormal：网络异常。

        :return: The phase of this NetworkStatus.
        :rtype: str
        """
        return self._phase

    @phase.setter
    def phase(self, phase):
        r"""Sets the phase of this NetworkStatus.

        **参数解释**：网络资源的当前状态。 **取值范围**：可选值如下： - Creating：网络创建中。 - Active：网络正常。 - Abnormal：网络异常。

        :param phase: The phase of this NetworkStatus.
        :type phase: str
        """
        self._phase = phase

    @property
    def message(self):
        r"""Gets the message of this NetworkStatus.

        **参数解释**：网络异常原因的描述信息。 **取值范围**：不涉及。

        :return: The message of this NetworkStatus.
        :rtype: str
        """
        return self._message

    @message.setter
    def message(self, message):
        r"""Sets the message of this NetworkStatus.

        **参数解释**：网络异常原因的描述信息。 **取值范围**：不涉及。

        :param message: The message of this NetworkStatus.
        :type message: str
        """
        self._message = message

    @property
    def ipv6enable(self):
        r"""Gets the ipv6enable of this NetworkStatus.

        **参数解释**：网络是否已启用ipv6。 **取值范围**：不涉及。

        :return: The ipv6enable of this NetworkStatus.
        :rtype: bool
        """
        return self._ipv6enable

    @ipv6enable.setter
    def ipv6enable(self, ipv6enable):
        r"""Sets the ipv6enable of this NetworkStatus.

        **参数解释**：网络是否已启用ipv6。 **取值范围**：不涉及。

        :param ipv6enable: The ipv6enable of this NetworkStatus.
        :type ipv6enable: bool
        """
        self._ipv6enable = ipv6enable

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this NetworkStatus.

        **参数解释**：网络对应的VPC ID。 **取值范围**：不涉及。

        :return: The vpc_id of this NetworkStatus.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this NetworkStatus.

        **参数解释**：网络对应的VPC ID。 **取值范围**：不涉及。

        :param vpc_id: The vpc_id of this NetworkStatus.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def extend_cidrs(self):
        r"""Gets the extend_cidrs of this NetworkStatus.

        **参数解释**：已添加的扩展网段列表。 **取值范围**：不涉及。

        :return: The extend_cidrs of this NetworkStatus.
        :rtype: list[str]
        """
        return self._extend_cidrs

    @extend_cidrs.setter
    def extend_cidrs(self, extend_cidrs):
        r"""Sets the extend_cidrs of this NetworkStatus.

        **参数解释**：已添加的扩展网段列表。 **取值范围**：不涉及。

        :param extend_cidrs: The extend_cidrs of this NetworkStatus.
        :type extend_cidrs: list[str]
        """
        self._extend_cidrs = extend_cidrs

    @property
    def subnets(self):
        r"""Gets the subnets of this NetworkStatus.

        **参数解释**：网络中子网的状态信息列表。

        :return: The subnets of this NetworkStatus.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.SubnetStatus`]
        """
        return self._subnets

    @subnets.setter
    def subnets(self, subnets):
        r"""Sets the subnets of this NetworkStatus.

        **参数解释**：网络中子网的状态信息列表。

        :param subnets: The subnets of this NetworkStatus.
        :type subnets: list[:class:`huaweicloudsdkmodelarts.v1.SubnetStatus`]
        """
        self._subnets = subnets

    @property
    def express_gateway(self):
        r"""Gets the express_gateway of this NetworkStatus.

        :return: The express_gateway of this NetworkStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ExpressGatewayStatus`
        """
        return self._express_gateway

    @express_gateway.setter
    def express_gateway(self, express_gateway):
        r"""Sets the express_gateway of this NetworkStatus.

        :param express_gateway: The express_gateway of this NetworkStatus.
        :type express_gateway: :class:`huaweicloudsdkmodelarts.v1.ExpressGatewayStatus`
        """
        self._express_gateway = express_gateway

    @property
    def connection_status(self):
        r"""Gets the connection_status of this NetworkStatus.

        :return: The connection_status of this NetworkStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NetworkConnectionStatus`
        """
        return self._connection_status

    @connection_status.setter
    def connection_status(self, connection_status):
        r"""Sets the connection_status of this NetworkStatus.

        :param connection_status: The connection_status of this NetworkStatus.
        :type connection_status: :class:`huaweicloudsdkmodelarts.v1.NetworkConnectionStatus`
        """
        self._connection_status = connection_status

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
        if not isinstance(other, NetworkStatus):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
