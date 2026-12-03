# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentIdentityConfigurationAuthorizerConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'urn': 'str',
        'custom_jwt': 'CoreAgentIdentityConfigurationAuthorizerConfigurationCustomJwt',
        'key_auth': 'CoreAgentIdentityConfigurationAuthorizerConfigurationKeyAuth',
        'iam_auth': 'CoreRunIamAuthorizerConfiguration'
    }

    attribute_map = {
        'urn': 'urn',
        'custom_jwt': 'custom_jwt',
        'key_auth': 'key_auth',
        'iam_auth': 'iam_auth'
    }

    def __init__(self, urn=None, custom_jwt=None, key_auth=None, iam_auth=None):
        r"""CoreAgentIdentityConfigurationAuthorizerConfiguration

        The model defined in huaweicloud sdk

        :param urn: **参数解释**： 系统自动生成的资源标识符，用于唯一标识认证配置。 **约束限制**： 系统自动生成，请求时不传，响应时返回。 **取值范围**： 长度为0-1024个字符。 **默认取值**： 不涉及。
        :type urn: str
        :param custom_jwt: 
        :type custom_jwt: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationCustomJwt`
        :param key_auth: 
        :type key_auth: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationKeyAuth`
        :param iam_auth: 
        :type iam_auth: :class:`huaweicloudsdkagentarts.v1.CoreRunIamAuthorizerConfiguration`
        """
        
        

        self._urn = None
        self._custom_jwt = None
        self._key_auth = None
        self._iam_auth = None
        self.discriminator = None

        if urn is not None:
            self.urn = urn
        if custom_jwt is not None:
            self.custom_jwt = custom_jwt
        if key_auth is not None:
            self.key_auth = key_auth
        if iam_auth is not None:
            self.iam_auth = iam_auth

    @property
    def urn(self):
        r"""Gets the urn of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        **参数解释**： 系统自动生成的资源标识符，用于唯一标识认证配置。 **约束限制**： 系统自动生成，请求时不传，响应时返回。 **取值范围**： 长度为0-1024个字符。 **默认取值**： 不涉及。

        :return: The urn of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :rtype: str
        """
        return self._urn

    @urn.setter
    def urn(self, urn):
        r"""Sets the urn of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        **参数解释**： 系统自动生成的资源标识符，用于唯一标识认证配置。 **约束限制**： 系统自动生成，请求时不传，响应时返回。 **取值范围**： 长度为0-1024个字符。 **默认取值**： 不涉及。

        :param urn: The urn of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :type urn: str
        """
        self._urn = urn

    @property
    def custom_jwt(self):
        r"""Gets the custom_jwt of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :return: The custom_jwt of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationCustomJwt`
        """
        return self._custom_jwt

    @custom_jwt.setter
    def custom_jwt(self, custom_jwt):
        r"""Sets the custom_jwt of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :param custom_jwt: The custom_jwt of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :type custom_jwt: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationCustomJwt`
        """
        self._custom_jwt = custom_jwt

    @property
    def key_auth(self):
        r"""Gets the key_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :return: The key_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationKeyAuth`
        """
        return self._key_auth

    @key_auth.setter
    def key_auth(self, key_auth):
        r"""Sets the key_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :param key_auth: The key_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :type key_auth: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfigurationKeyAuth`
        """
        self._key_auth = key_auth

    @property
    def iam_auth(self):
        r"""Gets the iam_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :return: The iam_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreRunIamAuthorizerConfiguration`
        """
        return self._iam_auth

    @iam_auth.setter
    def iam_auth(self, iam_auth):
        r"""Sets the iam_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.

        :param iam_auth: The iam_auth of this CoreAgentIdentityConfigurationAuthorizerConfiguration.
        :type iam_auth: :class:`huaweicloudsdkagentarts.v1.CoreRunIamAuthorizerConfiguration`
        """
        self._iam_auth = iam_auth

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
        if not isinstance(other, CoreAgentIdentityConfigurationAuthorizerConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
