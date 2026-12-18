# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseModelNetworkConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'network_mode': 'str',
        'gateway_id': 'str',
        'vpc_id': 'str',
        'subnet_id': 'str',
        'security_group_ids': 'list[str]'
    }

    attribute_map = {
        'network_mode': 'network_mode',
        'gateway_id': 'gateway_id',
        'vpc_id': 'vpc_id',
        'subnet_id': 'subnet_id',
        'security_group_ids': 'security_group_ids'
    }

    def __init__(self, network_mode=None, gateway_id=None, vpc_id=None, subnet_id=None, security_group_ids=None):
        r"""CoreKnowledgeBaseModelNetworkConfiguration

        The model defined in huaweicloud sdk

        :param network_mode: 网络模式。（public：公网访问；vpc：VPC 内网访问）
        :type network_mode: str
        :param gateway_id: 网关 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64
        :type gateway_id: str
        :param vpc_id: VPC ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64
        :type vpc_id: str
        :param subnet_id: 子网 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64
        :type subnet_id: str
        :param security_group_ids: 安全组 ID 列表，network_mode 为 vpc 时必填，数组长度：0 - 64
        :type security_group_ids: list[str]
        """
        
        

        self._network_mode = None
        self._gateway_id = None
        self._vpc_id = None
        self._subnet_id = None
        self._security_group_ids = None
        self.discriminator = None

        if network_mode is not None:
            self.network_mode = network_mode
        if gateway_id is not None:
            self.gateway_id = gateway_id
        if vpc_id is not None:
            self.vpc_id = vpc_id
        if subnet_id is not None:
            self.subnet_id = subnet_id
        if security_group_ids is not None:
            self.security_group_ids = security_group_ids

    @property
    def network_mode(self):
        r"""Gets the network_mode of this CoreKnowledgeBaseModelNetworkConfiguration.

        网络模式。（public：公网访问；vpc：VPC 内网访问）

        :return: The network_mode of this CoreKnowledgeBaseModelNetworkConfiguration.
        :rtype: str
        """
        return self._network_mode

    @network_mode.setter
    def network_mode(self, network_mode):
        r"""Sets the network_mode of this CoreKnowledgeBaseModelNetworkConfiguration.

        网络模式。（public：公网访问；vpc：VPC 内网访问）

        :param network_mode: The network_mode of this CoreKnowledgeBaseModelNetworkConfiguration.
        :type network_mode: str
        """
        self._network_mode = network_mode

    @property
    def gateway_id(self):
        r"""Gets the gateway_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        网关 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :return: The gateway_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :rtype: str
        """
        return self._gateway_id

    @gateway_id.setter
    def gateway_id(self, gateway_id):
        r"""Sets the gateway_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        网关 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :param gateway_id: The gateway_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :type gateway_id: str
        """
        self._gateway_id = gateway_id

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        VPC ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :return: The vpc_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        VPC ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :param vpc_id: The vpc_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        子网 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :return: The subnet_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this CoreKnowledgeBaseModelNetworkConfiguration.

        子网 ID，network_mode 为 vpc 时必填，最小长度：0，最大长度：64

        :param subnet_id: The subnet_id of this CoreKnowledgeBaseModelNetworkConfiguration.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def security_group_ids(self):
        r"""Gets the security_group_ids of this CoreKnowledgeBaseModelNetworkConfiguration.

        安全组 ID 列表，network_mode 为 vpc 时必填，数组长度：0 - 64

        :return: The security_group_ids of this CoreKnowledgeBaseModelNetworkConfiguration.
        :rtype: list[str]
        """
        return self._security_group_ids

    @security_group_ids.setter
    def security_group_ids(self, security_group_ids):
        r"""Sets the security_group_ids of this CoreKnowledgeBaseModelNetworkConfiguration.

        安全组 ID 列表，network_mode 为 vpc 时必填，数组长度：0 - 64

        :param security_group_ids: The security_group_ids of this CoreKnowledgeBaseModelNetworkConfiguration.
        :type security_group_ids: list[str]
        """
        self._security_group_ids = security_group_ids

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
        if not isinstance(other, CoreKnowledgeBaseModelNetworkConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
