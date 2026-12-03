# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayTargetInferenceProviderPrefix:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'separator': 'str',
        'strip': 'bool'
    }

    attribute_map = {
        'separator': 'separator',
        'strip': 'strip'
    }

    def __init__(self, separator=None, strip=None):
        r"""CoreGatewayTargetInferenceProviderPrefix

        The model defined in huaweicloud sdk

        :param separator: **参数解释：** 将前缀与模型名称分隔开的单个字符（例如&#39;.&#39;）。 **约束限制：** 不涉及。 **取值范围：** - &#39;.&#39;: 用&#39;.&#39;分隔。 - &#39;/&#39;: 用&#39;/&#39;分隔。 **默认取值：** 默认值为&#39;.&#39;。 
        :type separator: str
        :param strip: **参数解释：** 客户端是否可以省略模型ID中的提供者前缀。 **约束限制：** 不涉及。 **取值范围：** true: 网关将接受不带前缀的模型ID，并在转发给提供者之前恢复完整的带前缀形式。 false: 网关将仅接受带前缀的模型ID。 **默认取值：** false 
        :type strip: bool
        """
        
        

        self._separator = None
        self._strip = None
        self.discriminator = None

        if separator is not None:
            self.separator = separator
        if strip is not None:
            self.strip = strip

    @property
    def separator(self):
        r"""Gets the separator of this CoreGatewayTargetInferenceProviderPrefix.

        **参数解释：** 将前缀与模型名称分隔开的单个字符（例如'.'）。 **约束限制：** 不涉及。 **取值范围：** - '.': 用'.'分隔。 - '/': 用'/'分隔。 **默认取值：** 默认值为'.'。 

        :return: The separator of this CoreGatewayTargetInferenceProviderPrefix.
        :rtype: str
        """
        return self._separator

    @separator.setter
    def separator(self, separator):
        r"""Sets the separator of this CoreGatewayTargetInferenceProviderPrefix.

        **参数解释：** 将前缀与模型名称分隔开的单个字符（例如'.'）。 **约束限制：** 不涉及。 **取值范围：** - '.': 用'.'分隔。 - '/': 用'/'分隔。 **默认取值：** 默认值为'.'。 

        :param separator: The separator of this CoreGatewayTargetInferenceProviderPrefix.
        :type separator: str
        """
        self._separator = separator

    @property
    def strip(self):
        r"""Gets the strip of this CoreGatewayTargetInferenceProviderPrefix.

        **参数解释：** 客户端是否可以省略模型ID中的提供者前缀。 **约束限制：** 不涉及。 **取值范围：** true: 网关将接受不带前缀的模型ID，并在转发给提供者之前恢复完整的带前缀形式。 false: 网关将仅接受带前缀的模型ID。 **默认取值：** false 

        :return: The strip of this CoreGatewayTargetInferenceProviderPrefix.
        :rtype: bool
        """
        return self._strip

    @strip.setter
    def strip(self, strip):
        r"""Sets the strip of this CoreGatewayTargetInferenceProviderPrefix.

        **参数解释：** 客户端是否可以省略模型ID中的提供者前缀。 **约束限制：** 不涉及。 **取值范围：** true: 网关将接受不带前缀的模型ID，并在转发给提供者之前恢复完整的带前缀形式。 false: 网关将仅接受带前缀的模型ID。 **默认取值：** false 

        :param strip: The strip of this CoreGatewayTargetInferenceProviderPrefix.
        :type strip: bool
        """
        self._strip = strip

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
        if not isinstance(other, CoreGatewayTargetInferenceProviderPrefix):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
