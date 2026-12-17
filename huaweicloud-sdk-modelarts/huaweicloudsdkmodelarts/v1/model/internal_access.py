# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class InternalAccess:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'domain': 'str',
        'ports': 'list[PortConfig]'
    }

    attribute_map = {
        'domain': 'domain',
        'ports': 'ports'
    }

    def __init__(self, domain=None, ports=None):
        r"""InternalAccess

        The model defined in huaweicloud sdk

        :param domain: **参数解释：** 集群内部访问域名。
        :type domain: str
        :param ports: **参数解释：** 端口列表（含主端口及额外端口）。
        :type ports: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        """
        
        

        self._domain = None
        self._ports = None
        self.discriminator = None

        if domain is not None:
            self.domain = domain
        if ports is not None:
            self.ports = ports

    @property
    def domain(self):
        r"""Gets the domain of this InternalAccess.

        **参数解释：** 集群内部访问域名。

        :return: The domain of this InternalAccess.
        :rtype: str
        """
        return self._domain

    @domain.setter
    def domain(self, domain):
        r"""Sets the domain of this InternalAccess.

        **参数解释：** 集群内部访问域名。

        :param domain: The domain of this InternalAccess.
        :type domain: str
        """
        self._domain = domain

    @property
    def ports(self):
        r"""Gets the ports of this InternalAccess.

        **参数解释：** 端口列表（含主端口及额外端口）。

        :return: The ports of this InternalAccess.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        """
        return self._ports

    @ports.setter
    def ports(self, ports):
        r"""Sets the ports of this InternalAccess.

        **参数解释：** 端口列表（含主端口及额外端口）。

        :param ports: The ports of this InternalAccess.
        :type ports: list[:class:`huaweicloudsdkmodelarts.v1.PortConfig`]
        """
        self._ports = ports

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
        if not isinstance(other, InternalAccess):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
