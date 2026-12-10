# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class IngressVpcConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'status': 'str',
        'subnet_id': 'str',
        'ip_address': 'str',
        'default_private_zone_domain_name': 'str'
    }

    attribute_map = {
        'status': 'status',
        'subnet_id': 'subnet_id',
        'ip_address': 'ip_address',
        'default_private_zone_domain_name': 'default_private_zone_domain_name'
    }

    def __init__(self, status=None, subnet_id=None, ip_address=None, default_private_zone_domain_name=None):
        r"""IngressVpcConfig

        The model defined in huaweicloud sdk

        :param status: **参数解释**: 入站网络状态。 **取值范围**： CREATING：创建中；ACTIVE：已就绪；FAILED：创建失败。
        :type status: str
        :param subnet_id: **参数解释**: 子网ID，用于指定Ingress关联的子网。获取方式：在VPC控制台获取，进入子网列表页面，在子网列表中，单击目标子网名称超链接，进入子网详情页面，在子网的“基本信息”页签中，查看子网的“网络ID”。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔）。
        :type subnet_id: str
        :param ip_address: **参数解释**: 分配的IP地址，由系统自动分配，用于通过VPC内部网络访问Agent运行时。 **取值范围**： IPv4格式，长度为 1 - 48 个字符。
        :type ip_address: str
        :param default_private_zone_domain_name: **参数解释**: 默认私网域名，通过该域名可在VPC内部访问Agent运行时，仅当status为ACTIVE时有值。 **取值范围**： 长度为 1 - 128 个字符。
        :type default_private_zone_domain_name: str
        """
        
        

        self._status = None
        self._subnet_id = None
        self._ip_address = None
        self._default_private_zone_domain_name = None
        self.discriminator = None

        if status is not None:
            self.status = status
        if subnet_id is not None:
            self.subnet_id = subnet_id
        if ip_address is not None:
            self.ip_address = ip_address
        if default_private_zone_domain_name is not None:
            self.default_private_zone_domain_name = default_private_zone_domain_name

    @property
    def status(self):
        r"""Gets the status of this IngressVpcConfig.

        **参数解释**: 入站网络状态。 **取值范围**： CREATING：创建中；ACTIVE：已就绪；FAILED：创建失败。

        :return: The status of this IngressVpcConfig.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this IngressVpcConfig.

        **参数解释**: 入站网络状态。 **取值范围**： CREATING：创建中；ACTIVE：已就绪；FAILED：创建失败。

        :param status: The status of this IngressVpcConfig.
        :type status: str
        """
        self._status = status

    @property
    def subnet_id(self):
        r"""Gets the subnet_id of this IngressVpcConfig.

        **参数解释**: 子网ID，用于指定Ingress关联的子网。获取方式：在VPC控制台获取，进入子网列表页面，在子网列表中，单击目标子网名称超链接，进入子网详情页面，在子网的“基本信息”页签中，查看子网的“网络ID”。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔）。

        :return: The subnet_id of this IngressVpcConfig.
        :rtype: str
        """
        return self._subnet_id

    @subnet_id.setter
    def subnet_id(self, subnet_id):
        r"""Sets the subnet_id of this IngressVpcConfig.

        **参数解释**: 子网ID，用于指定Ingress关联的子网。获取方式：在VPC控制台获取，进入子网列表页面，在子网列表中，单击目标子网名称超链接，进入子网详情页面，在子网的“基本信息”页签中，查看子网的“网络ID”。 **取值范围**： 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔）。

        :param subnet_id: The subnet_id of this IngressVpcConfig.
        :type subnet_id: str
        """
        self._subnet_id = subnet_id

    @property
    def ip_address(self):
        r"""Gets the ip_address of this IngressVpcConfig.

        **参数解释**: 分配的IP地址，由系统自动分配，用于通过VPC内部网络访问Agent运行时。 **取值范围**： IPv4格式，长度为 1 - 48 个字符。

        :return: The ip_address of this IngressVpcConfig.
        :rtype: str
        """
        return self._ip_address

    @ip_address.setter
    def ip_address(self, ip_address):
        r"""Sets the ip_address of this IngressVpcConfig.

        **参数解释**: 分配的IP地址，由系统自动分配，用于通过VPC内部网络访问Agent运行时。 **取值范围**： IPv4格式，长度为 1 - 48 个字符。

        :param ip_address: The ip_address of this IngressVpcConfig.
        :type ip_address: str
        """
        self._ip_address = ip_address

    @property
    def default_private_zone_domain_name(self):
        r"""Gets the default_private_zone_domain_name of this IngressVpcConfig.

        **参数解释**: 默认私网域名，通过该域名可在VPC内部访问Agent运行时，仅当status为ACTIVE时有值。 **取值范围**： 长度为 1 - 128 个字符。

        :return: The default_private_zone_domain_name of this IngressVpcConfig.
        :rtype: str
        """
        return self._default_private_zone_domain_name

    @default_private_zone_domain_name.setter
    def default_private_zone_domain_name(self, default_private_zone_domain_name):
        r"""Sets the default_private_zone_domain_name of this IngressVpcConfig.

        **参数解释**: 默认私网域名，通过该域名可在VPC内部访问Agent运行时，仅当status为ACTIVE时有值。 **取值范围**： 长度为 1 - 128 个字符。

        :param default_private_zone_domain_name: The default_private_zone_domain_name of this IngressVpcConfig.
        :type default_private_zone_domain_name: str
        """
        self._default_private_zone_domain_name = default_private_zone_domain_name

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
        if not isinstance(other, IngressVpcConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
