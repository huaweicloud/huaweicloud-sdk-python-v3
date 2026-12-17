# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchUpdatePublicRecordsetsUpdateValue:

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
        r"""BatchUpdatePublicRecordsetsUpdateValue

        The model defined in huaweicloud sdk

        :param key: **参数解释：** 待修改信息的键。 **约束限制：** 不涉及。 **取值范围：** - host_name：主机记录。 - rr_value：记录值。  **默认取值：** 不涉及。
        :type key: str
        :param values: **参数解释：** 待修改信息的值。 该字段为字符串数组，每个元素为一条待修改的值，与key字段配合使用，对应host_name（主机记录）或rr_value（记录值）的修改值。 **约束限制：** 不涉及。
        :type values: list[str]
        """
        
        

        self._key = None
        self._values = None
        self.discriminator = None

        self.key = key
        self.values = values

    @property
    def key(self):
        r"""Gets the key of this BatchUpdatePublicRecordsetsUpdateValue.

        **参数解释：** 待修改信息的键。 **约束限制：** 不涉及。 **取值范围：** - host_name：主机记录。 - rr_value：记录值。  **默认取值：** 不涉及。

        :return: The key of this BatchUpdatePublicRecordsetsUpdateValue.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this BatchUpdatePublicRecordsetsUpdateValue.

        **参数解释：** 待修改信息的键。 **约束限制：** 不涉及。 **取值范围：** - host_name：主机记录。 - rr_value：记录值。  **默认取值：** 不涉及。

        :param key: The key of this BatchUpdatePublicRecordsetsUpdateValue.
        :type key: str
        """
        self._key = key

    @property
    def values(self):
        r"""Gets the values of this BatchUpdatePublicRecordsetsUpdateValue.

        **参数解释：** 待修改信息的值。 该字段为字符串数组，每个元素为一条待修改的值，与key字段配合使用，对应host_name（主机记录）或rr_value（记录值）的修改值。 **约束限制：** 不涉及。

        :return: The values of this BatchUpdatePublicRecordsetsUpdateValue.
        :rtype: list[str]
        """
        return self._values

    @values.setter
    def values(self, values):
        r"""Sets the values of this BatchUpdatePublicRecordsetsUpdateValue.

        **参数解释：** 待修改信息的值。 该字段为字符串数组，每个元素为一条待修改的值，与key字段配合使用，对应host_name（主机记录）或rr_value（记录值）的修改值。 **约束限制：** 不涉及。

        :param values: The values of this BatchUpdatePublicRecordsetsUpdateValue.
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
        if not isinstance(other, BatchUpdatePublicRecordsetsUpdateValue):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
