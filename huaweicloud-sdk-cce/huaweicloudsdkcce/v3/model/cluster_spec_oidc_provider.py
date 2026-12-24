# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterSpecOidcProvider:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'oidc_provider_enabled': 'bool',
        'oidc_provider_url': 'str'
    }

    attribute_map = {
        'oidc_provider_enabled': 'oidcProviderEnabled',
        'oidc_provider_url': 'oidcProviderUrl'
    }

    def __init__(self, oidc_provider_enabled=None, oidc_provider_url=None):
        r"""ClusterSpecOidcProvider

        The model defined in huaweicloud sdk

        :param oidc_provider_enabled: **参数解释：** 是否开启集群的OIDC Provider功能。 **约束限制：** 不涉及 **取值范围：** - true: 已开启 - false: 未开启 **默认取值：** 不涉及
        :type oidc_provider_enabled: bool
        :param oidc_provider_url: **参数解释：** OIDC Provider的访问地址。 **约束限制：** 不涉及 **取值范围：** 不涉及 **默认取值：** 不涉及
        :type oidc_provider_url: str
        """
        
        

        self._oidc_provider_enabled = None
        self._oidc_provider_url = None
        self.discriminator = None

        if oidc_provider_enabled is not None:
            self.oidc_provider_enabled = oidc_provider_enabled
        if oidc_provider_url is not None:
            self.oidc_provider_url = oidc_provider_url

    @property
    def oidc_provider_enabled(self):
        r"""Gets the oidc_provider_enabled of this ClusterSpecOidcProvider.

        **参数解释：** 是否开启集群的OIDC Provider功能。 **约束限制：** 不涉及 **取值范围：** - true: 已开启 - false: 未开启 **默认取值：** 不涉及

        :return: The oidc_provider_enabled of this ClusterSpecOidcProvider.
        :rtype: bool
        """
        return self._oidc_provider_enabled

    @oidc_provider_enabled.setter
    def oidc_provider_enabled(self, oidc_provider_enabled):
        r"""Sets the oidc_provider_enabled of this ClusterSpecOidcProvider.

        **参数解释：** 是否开启集群的OIDC Provider功能。 **约束限制：** 不涉及 **取值范围：** - true: 已开启 - false: 未开启 **默认取值：** 不涉及

        :param oidc_provider_enabled: The oidc_provider_enabled of this ClusterSpecOidcProvider.
        :type oidc_provider_enabled: bool
        """
        self._oidc_provider_enabled = oidc_provider_enabled

    @property
    def oidc_provider_url(self):
        r"""Gets the oidc_provider_url of this ClusterSpecOidcProvider.

        **参数解释：** OIDC Provider的访问地址。 **约束限制：** 不涉及 **取值范围：** 不涉及 **默认取值：** 不涉及

        :return: The oidc_provider_url of this ClusterSpecOidcProvider.
        :rtype: str
        """
        return self._oidc_provider_url

    @oidc_provider_url.setter
    def oidc_provider_url(self, oidc_provider_url):
        r"""Sets the oidc_provider_url of this ClusterSpecOidcProvider.

        **参数解释：** OIDC Provider的访问地址。 **约束限制：** 不涉及 **取值范围：** 不涉及 **默认取值：** 不涉及

        :param oidc_provider_url: The oidc_provider_url of this ClusterSpecOidcProvider.
        :type oidc_provider_url: str
        """
        self._oidc_provider_url = oidc_provider_url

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
        if not isinstance(other, ClusterSpecOidcProvider):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
