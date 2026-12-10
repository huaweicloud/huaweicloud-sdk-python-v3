# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayTargetInferenceModelEntry:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'model': 'str'
    }

    attribute_map = {
        'model': 'model'
    }

    def __init__(self, model=None):
        r"""CoreGatewayTargetInferenceModelEntry

        The model defined in huaweicloud sdk

        :param model: **参数解释：** 模型ID或用于标识模型的通配模式（例如，anthropic.claude-opus-* 或 openai.gpt-oss-*）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符、点、下划线、星号、问号和@符号组成的路径格式。 **默认取值：** 不涉及。 
        :type model: str
        """
        
        

        self._model = None
        self.discriminator = None

        self.model = model

    @property
    def model(self):
        r"""Gets the model of this CoreGatewayTargetInferenceModelEntry.

        **参数解释：** 模型ID或用于标识模型的通配模式（例如，anthropic.claude-opus-* 或 openai.gpt-oss-*）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符、点、下划线、星号、问号和@符号组成的路径格式。 **默认取值：** 不涉及。 

        :return: The model of this CoreGatewayTargetInferenceModelEntry.
        :rtype: str
        """
        return self._model

    @model.setter
    def model(self, model):
        r"""Sets the model of this CoreGatewayTargetInferenceModelEntry.

        **参数解释：** 模型ID或用于标识模型的通配模式（例如，anthropic.claude-opus-* 或 openai.gpt-oss-*）。 **约束限制：** 不涉及。 **取值范围：** 长度为1-256个字符。由字母、数字、连字符、点、下划线、星号、问号和@符号组成的路径格式。 **默认取值：** 不涉及。 

        :param model: The model of this CoreGatewayTargetInferenceModelEntry.
        :type model: str
        """
        self._model = model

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
        if not isinstance(other, CoreGatewayTargetInferenceModelEntry):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
