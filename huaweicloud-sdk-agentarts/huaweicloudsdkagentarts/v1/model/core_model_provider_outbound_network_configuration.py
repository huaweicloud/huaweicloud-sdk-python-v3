# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreModelProviderOutboundNetworkConfiguration:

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
        'vpc_config': 'CoreGatewayVpcConfig'
    }

    attribute_map = {
        'network_mode': 'network_mode',
        'vpc_config': 'vpc_config'
    }

    def __init__(self, network_mode=None, vpc_config=None):
        r"""CoreModelProviderOutboundNetworkConfiguration

        The model defined in huaweicloud sdk

        :param network_mode: **参数解释：** 网络模式。 **约束限制：** 不涉及。 **取值范围：** - &#x60;public&#x60;: 使用公网访问 - &#x60;vpc&#x60;: 使用VPC网络访问（需配置vpc_config） **默认取值：** public。 
        :type network_mode: str
        :param vpc_config: 
        :type vpc_config: :class:`huaweicloudsdkagentarts.v1.CoreGatewayVpcConfig`
        """
        
        

        self._network_mode = None
        self._vpc_config = None
        self.discriminator = None

        if network_mode is not None:
            self.network_mode = network_mode
        if vpc_config is not None:
            self.vpc_config = vpc_config

    @property
    def network_mode(self):
        r"""Gets the network_mode of this CoreModelProviderOutboundNetworkConfiguration.

        **参数解释：** 网络模式。 **约束限制：** 不涉及。 **取值范围：** - `public`: 使用公网访问 - `vpc`: 使用VPC网络访问（需配置vpc_config） **默认取值：** public。 

        :return: The network_mode of this CoreModelProviderOutboundNetworkConfiguration.
        :rtype: str
        """
        return self._network_mode

    @network_mode.setter
    def network_mode(self, network_mode):
        r"""Sets the network_mode of this CoreModelProviderOutboundNetworkConfiguration.

        **参数解释：** 网络模式。 **约束限制：** 不涉及。 **取值范围：** - `public`: 使用公网访问 - `vpc`: 使用VPC网络访问（需配置vpc_config） **默认取值：** public。 

        :param network_mode: The network_mode of this CoreModelProviderOutboundNetworkConfiguration.
        :type network_mode: str
        """
        self._network_mode = network_mode

    @property
    def vpc_config(self):
        r"""Gets the vpc_config of this CoreModelProviderOutboundNetworkConfiguration.

        :return: The vpc_config of this CoreModelProviderOutboundNetworkConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayVpcConfig`
        """
        return self._vpc_config

    @vpc_config.setter
    def vpc_config(self, vpc_config):
        r"""Sets the vpc_config of this CoreModelProviderOutboundNetworkConfiguration.

        :param vpc_config: The vpc_config of this CoreModelProviderOutboundNetworkConfiguration.
        :type vpc_config: :class:`huaweicloudsdkagentarts.v1.CoreGatewayVpcConfig`
        """
        self._vpc_config = vpc_config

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
        if not isinstance(other, CoreModelProviderOutboundNetworkConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
