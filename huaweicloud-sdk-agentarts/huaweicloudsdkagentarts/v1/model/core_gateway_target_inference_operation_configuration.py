# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayTargetInferenceOperationConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'path': 'str',
        'provider_path': 'str',
        'models': 'list[CoreGatewayTargetInferenceModelEntry]'
    }

    attribute_map = {
        'path': 'path',
        'provider_path': 'provider_path',
        'models': 'models'
    }

    def __init__(self, path=None, provider_path=None, models=None):
        r"""CoreGatewayTargetInferenceOperationConfiguration

        The model defined in huaweicloud sdk

        :param path: **参数解释：** 该操作请求路径（例如：/v1/messages或/v1/responses）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 
        :type path: str
        :param provider_path: **参数解释：** 如果提供者路径与请求路径不同，则用于转发请求的提供者路径。例如，当提供者期望的路径与面向客户端的/v1/messages不同时，可以使用/anthropic/v1/messages。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 
        :type provider_path: str
        :param models: **参数解释：** 支持此操作的模型列表。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-100个。 **默认取值：** 不涉及。 
        :type models: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelEntry`]
        """
        
        

        self._path = None
        self._provider_path = None
        self._models = None
        self.discriminator = None

        self.path = path
        if provider_path is not None:
            self.provider_path = provider_path
        self.models = models

    @property
    def path(self):
        r"""Gets the path of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 该操作请求路径（例如：/v1/messages或/v1/responses）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 

        :return: The path of this CoreGatewayTargetInferenceOperationConfiguration.
        :rtype: str
        """
        return self._path

    @path.setter
    def path(self, path):
        r"""Sets the path of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 该操作请求路径（例如：/v1/messages或/v1/responses）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 

        :param path: The path of this CoreGatewayTargetInferenceOperationConfiguration.
        :type path: str
        """
        self._path = path

    @property
    def provider_path(self):
        r"""Gets the provider_path of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 如果提供者路径与请求路径不同，则用于转发请求的提供者路径。例如，当提供者期望的路径与面向客户端的/v1/messages不同时，可以使用/anthropic/v1/messages。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 

        :return: The provider_path of this CoreGatewayTargetInferenceOperationConfiguration.
        :rtype: str
        """
        return self._provider_path

    @provider_path.setter
    def provider_path(self, provider_path):
        r"""Sets the provider_path of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 如果提供者路径与请求路径不同，则用于转发请求的提供者路径。例如，当提供者期望的路径与面向客户端的/v1/messages不同时，可以使用/anthropic/v1/messages。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符（-）、点（.）、下划线（_）和正斜杠（/）组成的一个或多个字符的连续串。 **默认取值：** 不涉及。 

        :param provider_path: The provider_path of this CoreGatewayTargetInferenceOperationConfiguration.
        :type provider_path: str
        """
        self._provider_path = provider_path

    @property
    def models(self):
        r"""Gets the models of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 支持此操作的模型列表。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-100个。 **默认取值：** 不涉及。 

        :return: The models of this CoreGatewayTargetInferenceOperationConfiguration.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelEntry`]
        """
        return self._models

    @models.setter
    def models(self, models):
        r"""Sets the models of this CoreGatewayTargetInferenceOperationConfiguration.

        **参数解释：** 支持此操作的模型列表。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-100个。 **默认取值：** 不涉及。 

        :param models: The models of this CoreGatewayTargetInferenceOperationConfiguration.
        :type models: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelEntry`]
        """
        self._models = models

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
        if not isinstance(other, CoreGatewayTargetInferenceOperationConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
