# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayTargetInferenceConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'endpoint': 'str',
        'operations': 'list[CoreGatewayTargetInferenceOperationConfiguration]',
        'model_mapping': 'CoreGatewayTargetInferenceModelMapping'
    }

    attribute_map = {
        'endpoint': 'endpoint',
        'operations': 'operations',
        'model_mapping': 'model_mapping'
    }

    def __init__(self, endpoint=None, operations=None, model_mapping=None):
        r"""CoreGatewayTargetInferenceConfiguration

        The model defined in huaweicloud sdk

        :param endpoint: **参数解释：** 网关转发请求时，推理提供者的HTTPS端点。 **约束限制：** 不涉及。 **取值范围：** 长度为1-2048个字符。以https://开头的完整URL。 **默认取值：** 不涉及。 
        :type endpoint: str
        :param operations: **参数解释：** 特定推理操作的配置，包括其请求路径以及该操作支持的模型。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-10个，可联系技术调整配额。 **默认取值：** 不涉及。 
        :type operations: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceOperationConfiguration`]
        :param model_mapping: 
        :type model_mapping: :class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelMapping`
        """
        
        

        self._endpoint = None
        self._operations = None
        self._model_mapping = None
        self.discriminator = None

        if endpoint is not None:
            self.endpoint = endpoint
        if operations is not None:
            self.operations = operations
        if model_mapping is not None:
            self.model_mapping = model_mapping

    @property
    def endpoint(self):
        r"""Gets the endpoint of this CoreGatewayTargetInferenceConfiguration.

        **参数解释：** 网关转发请求时，推理提供者的HTTPS端点。 **约束限制：** 不涉及。 **取值范围：** 长度为1-2048个字符。以https://开头的完整URL。 **默认取值：** 不涉及。 

        :return: The endpoint of this CoreGatewayTargetInferenceConfiguration.
        :rtype: str
        """
        return self._endpoint

    @endpoint.setter
    def endpoint(self, endpoint):
        r"""Sets the endpoint of this CoreGatewayTargetInferenceConfiguration.

        **参数解释：** 网关转发请求时，推理提供者的HTTPS端点。 **约束限制：** 不涉及。 **取值范围：** 长度为1-2048个字符。以https://开头的完整URL。 **默认取值：** 不涉及。 

        :param endpoint: The endpoint of this CoreGatewayTargetInferenceConfiguration.
        :type endpoint: str
        """
        self._endpoint = endpoint

    @property
    def operations(self):
        r"""Gets the operations of this CoreGatewayTargetInferenceConfiguration.

        **参数解释：** 特定推理操作的配置，包括其请求路径以及该操作支持的模型。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-10个，可联系技术调整配额。 **默认取值：** 不涉及。 

        :return: The operations of this CoreGatewayTargetInferenceConfiguration.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceOperationConfiguration`]
        """
        return self._operations

    @operations.setter
    def operations(self, operations):
        r"""Sets the operations of this CoreGatewayTargetInferenceConfiguration.

        **参数解释：** 特定推理操作的配置，包括其请求路径以及该操作支持的模型。 **约束限制：** 不涉及。 **取值范围：** 数组长度为1-10个，可联系技术调整配额。 **默认取值：** 不涉及。 

        :param operations: The operations of this CoreGatewayTargetInferenceConfiguration.
        :type operations: list[:class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceOperationConfiguration`]
        """
        self._operations = operations

    @property
    def model_mapping(self):
        r"""Gets the model_mapping of this CoreGatewayTargetInferenceConfiguration.

        :return: The model_mapping of this CoreGatewayTargetInferenceConfiguration.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelMapping`
        """
        return self._model_mapping

    @model_mapping.setter
    def model_mapping(self, model_mapping):
        r"""Sets the model_mapping of this CoreGatewayTargetInferenceConfiguration.

        :param model_mapping: The model_mapping of this CoreGatewayTargetInferenceConfiguration.
        :type model_mapping: :class:`huaweicloudsdkagentarts.v1.CoreGatewayTargetInferenceModelMapping`
        """
        self._model_mapping = model_mapping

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
        if not isinstance(other, CoreGatewayTargetInferenceConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
