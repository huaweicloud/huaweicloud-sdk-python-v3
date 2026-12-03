# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreAgentIdentityConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'authorizer_type': 'str',
        'authorizer_configuration': 'CoreAgentIdentityConfigurationAuthorizerConfiguration'
    }

    attribute_map = {
        'authorizer_type': 'authorizer_type',
        'authorizer_configuration': 'authorizer_configuration'
    }

    def __init__(self, authorizer_type=None, authorizer_configuration=None):
        r"""CoreAgentIdentityConfiguration

        The model defined in huaweicloud sdk

        :param authorizer_type: **参数解释**： 智能体运行时所需的入站认证类型，智能体网关将根据该配置进行入站认证。 **约束限制**： 不涉及。 **取值范围**： 长度为1-10个字符。允许的值： - CUSTOM_JWT：OAuth 2.0认证方式，使用自定义JWT认证机制。 - IAM：使用IAM签名认证机制。 - API_KEY：使用自定义API Key进行认证。 **默认取值**： IAM
        :type authorizer_type: str
        :param authorizer_configuration: 
        :type authorizer_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfiguration`
        """
        
        

        self._authorizer_type = None
        self._authorizer_configuration = None
        self.discriminator = None

        self.authorizer_type = authorizer_type
        if authorizer_configuration is not None:
            self.authorizer_configuration = authorizer_configuration

    @property
    def authorizer_type(self):
        r"""Gets the authorizer_type of this CoreAgentIdentityConfiguration.

        **参数解释**： 智能体运行时所需的入站认证类型，智能体网关将根据该配置进行入站认证。 **约束限制**： 不涉及。 **取值范围**： 长度为1-10个字符。允许的值： - CUSTOM_JWT：OAuth 2.0认证方式，使用自定义JWT认证机制。 - IAM：使用IAM签名认证机制。 - API_KEY：使用自定义API Key进行认证。 **默认取值**： IAM

        :return: The authorizer_type of this CoreAgentIdentityConfiguration.
        :rtype: str
        """
        return self._authorizer_type

    @authorizer_type.setter
    def authorizer_type(self, authorizer_type):
        r"""Sets the authorizer_type of this CoreAgentIdentityConfiguration.

        **参数解释**： 智能体运行时所需的入站认证类型，智能体网关将根据该配置进行入站认证。 **约束限制**： 不涉及。 **取值范围**： 长度为1-10个字符。允许的值： - CUSTOM_JWT：OAuth 2.0认证方式，使用自定义JWT认证机制。 - IAM：使用IAM签名认证机制。 - API_KEY：使用自定义API Key进行认证。 **默认取值**： IAM

        :param authorizer_type: The authorizer_type of this CoreAgentIdentityConfiguration.
        :type authorizer_type: str
        """
        self._authorizer_type = authorizer_type

    @property
    def authorizer_configuration(self):
        r"""Gets the authorizer_configuration of this CoreAgentIdentityConfiguration.

        :return: The authorizer_configuration of this CoreAgentIdentityConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfiguration`
        """
        return self._authorizer_configuration

    @authorizer_configuration.setter
    def authorizer_configuration(self, authorizer_configuration):
        r"""Sets the authorizer_configuration of this CoreAgentIdentityConfiguration.

        :param authorizer_configuration: The authorizer_configuration of this CoreAgentIdentityConfiguration.
        :type authorizer_configuration: :class:`huaweicloudsdkagentarts.v1.CoreAgentIdentityConfigurationAuthorizerConfiguration`
        """
        self._authorizer_configuration = authorizer_configuration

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
        if not isinstance(other, CoreAgentIdentityConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
