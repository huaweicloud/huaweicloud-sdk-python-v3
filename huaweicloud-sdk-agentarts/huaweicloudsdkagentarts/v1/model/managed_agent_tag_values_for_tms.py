# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ManagedAgentTagValuesForTMS:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'key': 'str',
        'values': 'list[str]'
    }

    attribute_map = {
        'key': 'key',
        'values': 'values'
    }

    def __init__(self, key=None, values=None):
        r"""ManagedAgentTagValuesForTMS

        The model defined in huaweicloud sdk

        :param key: **参数解释**: 标签键。 **取值范围**: 最大长度128个unicode字符，key不能为空或者空字符串，不能为空格。
        :type key: str
        :param values: **参数解释**: 标签值列表，如果values为空列表，则表示any_value（查询任意value）。value之间为或的关系。 最小数量0，最大数量20，每个值最大长度255个unicode字符。
        :type values: list[str]
        """
        
        

        self._key = None
        self._values = None
        self.discriminator = None

        self.key = key
        if values is not None:
            self.values = values

    @property
    def key(self):
        r"""Gets the key of this ManagedAgentTagValuesForTMS.

        **参数解释**: 标签键。 **取值范围**: 最大长度128个unicode字符，key不能为空或者空字符串，不能为空格。

        :return: The key of this ManagedAgentTagValuesForTMS.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this ManagedAgentTagValuesForTMS.

        **参数解释**: 标签键。 **取值范围**: 最大长度128个unicode字符，key不能为空或者空字符串，不能为空格。

        :param key: The key of this ManagedAgentTagValuesForTMS.
        :type key: str
        """
        self._key = key

    @property
    def values(self):
        r"""Gets the values of this ManagedAgentTagValuesForTMS.

        **参数解释**: 标签值列表，如果values为空列表，则表示any_value（查询任意value）。value之间为或的关系。 最小数量0，最大数量20，每个值最大长度255个unicode字符。

        :return: The values of this ManagedAgentTagValuesForTMS.
        :rtype: list[str]
        """
        return self._values

    @values.setter
    def values(self, values):
        r"""Sets the values of this ManagedAgentTagValuesForTMS.

        **参数解释**: 标签值列表，如果values为空列表，则表示any_value（查询任意value）。value之间为或的关系。 最小数量0，最大数量20，每个值最大长度255个unicode字符。

        :param values: The values of this ManagedAgentTagValuesForTMS.
        :type values: list[str]
        """
        self._values = values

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
        if not isinstance(other, ManagedAgentTagValuesForTMS):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
