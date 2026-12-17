# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class FeatureSpec:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'feature_key': 'str',
        'required': 'str',
        'value_type': 'str',
        'allowed_values': 'list[str]'
    }

    attribute_map = {
        'feature_key': 'feature_key',
        'required': 'required',
        'value_type': 'value_type',
        'allowed_values': 'allowed_values'
    }

    def __init__(self, feature_key=None, required=None, value_type=None, allowed_values=None):
        r"""FeatureSpec

        The model defined in huaweicloud sdk

        :param feature_key: **参数解释**：feature_map 的键名。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type feature_key: str
        :param required: **参数解释**：该键的必选性。 **约束限制**：不涉及。 **取值范围**：required（创建时必须传）、conditional（满足条件时必传）、optional（可选）。 **默认取值**：不涉及。
        :type required: str
        :param value_type: **参数解释**：该键的取值类型。 **约束限制**：不涉及。 **取值范围**：enum（枚举）、boolean（布尔字符串）、string（自由字符串）、integer（整数字符串）。 **默认取值**：不涉及。
        :type value_type: str
        :param allowed_values: **参数解释**：value_type 为 enum 或 boolean 时的全部可选值。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-32；value_type 为 string 或 integer 时返回空数组。 **默认取值**：不涉及。
        :type allowed_values: list[str]
        """
        
        

        self._feature_key = None
        self._required = None
        self._value_type = None
        self._allowed_values = None
        self.discriminator = None

        self.feature_key = feature_key
        self.required = required
        self.value_type = value_type
        self.allowed_values = allowed_values

    @property
    def feature_key(self):
        r"""Gets the feature_key of this FeatureSpec.

        **参数解释**：feature_map 的键名。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The feature_key of this FeatureSpec.
        :rtype: str
        """
        return self._feature_key

    @feature_key.setter
    def feature_key(self, feature_key):
        r"""Sets the feature_key of this FeatureSpec.

        **参数解释**：feature_map 的键名。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param feature_key: The feature_key of this FeatureSpec.
        :type feature_key: str
        """
        self._feature_key = feature_key

    @property
    def required(self):
        r"""Gets the required of this FeatureSpec.

        **参数解释**：该键的必选性。 **约束限制**：不涉及。 **取值范围**：required（创建时必须传）、conditional（满足条件时必传）、optional（可选）。 **默认取值**：不涉及。

        :return: The required of this FeatureSpec.
        :rtype: str
        """
        return self._required

    @required.setter
    def required(self, required):
        r"""Sets the required of this FeatureSpec.

        **参数解释**：该键的必选性。 **约束限制**：不涉及。 **取值范围**：required（创建时必须传）、conditional（满足条件时必传）、optional（可选）。 **默认取值**：不涉及。

        :param required: The required of this FeatureSpec.
        :type required: str
        """
        self._required = required

    @property
    def value_type(self):
        r"""Gets the value_type of this FeatureSpec.

        **参数解释**：该键的取值类型。 **约束限制**：不涉及。 **取值范围**：enum（枚举）、boolean（布尔字符串）、string（自由字符串）、integer（整数字符串）。 **默认取值**：不涉及。

        :return: The value_type of this FeatureSpec.
        :rtype: str
        """
        return self._value_type

    @value_type.setter
    def value_type(self, value_type):
        r"""Sets the value_type of this FeatureSpec.

        **参数解释**：该键的取值类型。 **约束限制**：不涉及。 **取值范围**：enum（枚举）、boolean（布尔字符串）、string（自由字符串）、integer（整数字符串）。 **默认取值**：不涉及。

        :param value_type: The value_type of this FeatureSpec.
        :type value_type: str
        """
        self._value_type = value_type

    @property
    def allowed_values(self):
        r"""Gets the allowed_values of this FeatureSpec.

        **参数解释**：value_type 为 enum 或 boolean 时的全部可选值。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-32；value_type 为 string 或 integer 时返回空数组。 **默认取值**：不涉及。

        :return: The allowed_values of this FeatureSpec.
        :rtype: list[str]
        """
        return self._allowed_values

    @allowed_values.setter
    def allowed_values(self, allowed_values):
        r"""Sets the allowed_values of this FeatureSpec.

        **参数解释**：value_type 为 enum 或 boolean 时的全部可选值。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-32；value_type 为 string 或 integer 时返回空数组。 **默认取值**：不涉及。

        :param allowed_values: The allowed_values of this FeatureSpec.
        :type allowed_values: list[str]
        """
        self._allowed_values = allowed_values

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
        if not isinstance(other, FeatureSpec):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
