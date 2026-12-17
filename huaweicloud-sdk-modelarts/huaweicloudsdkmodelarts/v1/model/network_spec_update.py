# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NetworkSpecUpdate:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ipv6enable': 'bool',
        'extend_cidrs': 'list[str]',
        'subnets': 'list[Subnet]',
        'express_gateway': 'ExpressGateway',
        'connection': 'NetworkConnection'
    }

    attribute_map = {
        'ipv6enable': 'ipv6enable',
        'extend_cidrs': 'extendCidrs',
        'subnets': 'subnets',
        'express_gateway': 'expressGateway',
        'connection': 'connection'
    }

    def __init__(self, ipv6enable=None, extend_cidrs=None, subnets=None, express_gateway=None, connection=None):
        r"""NetworkSpecUpdate

        The model defined in huaweicloud sdk

        :param ipv6enable: **参数解释**：是否启用ipv6，一旦开启，将不能关闭。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type ipv6enable: bool
        :param extend_cidrs: **参数解释**：扩展网段列表，更新时支持新增或删除扩展网段；删除的扩展网段下不能仍有子网使用。 **约束限制**：最多5个；仅支持IPv4；掩码范围为3~28；新增的扩展网段不能与主网段、预留网段、其他扩展网段以及已打通的对端VPC网段重叠。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type extend_cidrs: list[str]
        :param subnets: **参数解释**：子网列表，更新时支持新增或删除子网；删除的子网需未被资源池或其他网络资源使用，且无业务端口占用。 **约束限制**：子网名称不能重复；子网cidr一旦创建不可修改，新增子网的cidr必须包含在网络cidr或某个扩展网段内，且子网间cidr不能重叠；至少包含一个普通子网。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type subnets: list[:class:`huaweicloudsdkmodelarts.v1.Subnet`]
        :param express_gateway: 
        :type express_gateway: :class:`huaweicloudsdkmodelarts.v1.ExpressGateway`
        :param connection: 
        :type connection: :class:`huaweicloudsdkmodelarts.v1.NetworkConnection`
        """
        
        

        self._ipv6enable = None
        self._extend_cidrs = None
        self._subnets = None
        self._express_gateway = None
        self._connection = None
        self.discriminator = None

        if ipv6enable is not None:
            self.ipv6enable = ipv6enable
        if extend_cidrs is not None:
            self.extend_cidrs = extend_cidrs
        if subnets is not None:
            self.subnets = subnets
        if express_gateway is not None:
            self.express_gateway = express_gateway
        if connection is not None:
            self.connection = connection

    @property
    def ipv6enable(self):
        r"""Gets the ipv6enable of this NetworkSpecUpdate.

        **参数解释**：是否启用ipv6，一旦开启，将不能关闭。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The ipv6enable of this NetworkSpecUpdate.
        :rtype: bool
        """
        return self._ipv6enable

    @ipv6enable.setter
    def ipv6enable(self, ipv6enable):
        r"""Sets the ipv6enable of this NetworkSpecUpdate.

        **参数解释**：是否启用ipv6，一旦开启，将不能关闭。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param ipv6enable: The ipv6enable of this NetworkSpecUpdate.
        :type ipv6enable: bool
        """
        self._ipv6enable = ipv6enable

    @property
    def extend_cidrs(self):
        r"""Gets the extend_cidrs of this NetworkSpecUpdate.

        **参数解释**：扩展网段列表，更新时支持新增或删除扩展网段；删除的扩展网段下不能仍有子网使用。 **约束限制**：最多5个；仅支持IPv4；掩码范围为3~28；新增的扩展网段不能与主网段、预留网段、其他扩展网段以及已打通的对端VPC网段重叠。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The extend_cidrs of this NetworkSpecUpdate.
        :rtype: list[str]
        """
        return self._extend_cidrs

    @extend_cidrs.setter
    def extend_cidrs(self, extend_cidrs):
        r"""Sets the extend_cidrs of this NetworkSpecUpdate.

        **参数解释**：扩展网段列表，更新时支持新增或删除扩展网段；删除的扩展网段下不能仍有子网使用。 **约束限制**：最多5个；仅支持IPv4；掩码范围为3~28；新增的扩展网段不能与主网段、预留网段、其他扩展网段以及已打通的对端VPC网段重叠。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param extend_cidrs: The extend_cidrs of this NetworkSpecUpdate.
        :type extend_cidrs: list[str]
        """
        self._extend_cidrs = extend_cidrs

    @property
    def subnets(self):
        r"""Gets the subnets of this NetworkSpecUpdate.

        **参数解释**：子网列表，更新时支持新增或删除子网；删除的子网需未被资源池或其他网络资源使用，且无业务端口占用。 **约束限制**：子网名称不能重复；子网cidr一旦创建不可修改，新增子网的cidr必须包含在网络cidr或某个扩展网段内，且子网间cidr不能重叠；至少包含一个普通子网。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The subnets of this NetworkSpecUpdate.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.Subnet`]
        """
        return self._subnets

    @subnets.setter
    def subnets(self, subnets):
        r"""Sets the subnets of this NetworkSpecUpdate.

        **参数解释**：子网列表，更新时支持新增或删除子网；删除的子网需未被资源池或其他网络资源使用，且无业务端口占用。 **约束限制**：子网名称不能重复；子网cidr一旦创建不可修改，新增子网的cidr必须包含在网络cidr或某个扩展网段内，且子网间cidr不能重叠；至少包含一个普通子网。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param subnets: The subnets of this NetworkSpecUpdate.
        :type subnets: list[:class:`huaweicloudsdkmodelarts.v1.Subnet`]
        """
        self._subnets = subnets

    @property
    def express_gateway(self):
        r"""Gets the express_gateway of this NetworkSpecUpdate.

        :return: The express_gateway of this NetworkSpecUpdate.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ExpressGateway`
        """
        return self._express_gateway

    @express_gateway.setter
    def express_gateway(self, express_gateway):
        r"""Sets the express_gateway of this NetworkSpecUpdate.

        :param express_gateway: The express_gateway of this NetworkSpecUpdate.
        :type express_gateway: :class:`huaweicloudsdkmodelarts.v1.ExpressGateway`
        """
        self._express_gateway = express_gateway

    @property
    def connection(self):
        r"""Gets the connection of this NetworkSpecUpdate.

        :return: The connection of this NetworkSpecUpdate.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NetworkConnection`
        """
        return self._connection

    @connection.setter
    def connection(self, connection):
        r"""Sets the connection of this NetworkSpecUpdate.

        :param connection: The connection of this NetworkSpecUpdate.
        :type connection: :class:`huaweicloudsdkmodelarts.v1.NetworkConnection`
        """
        self._connection = connection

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
        if not isinstance(other, NetworkSpecUpdate):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
