# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Taints:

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
        'value': 'str',
        'effect': 'str',
        'time_added': 'datetime'
    }

    attribute_map = {
        'key': 'key',
        'value': 'value',
        'effect': 'effect',
        'time_added': 'timeAdded'
    }

    def __init__(self, key=None, value=None, effect=None, time_added=None):
        r"""Taints

        The model defined in huaweicloud sdk

        :param key: **参数解释**：键。 **取值范围**：不涉及。
        :type key: str
        :param value: **参数解释**：值。 **取值范围**：不涉及。
        :type value: str
        :param effect: **参数解释**：作用效果。 **取值范围**：不涉及。
        :type effect: str
        :param time_added: **参数解释**：添加污点的时间。
        :type time_added: datetime
        """
        
        

        self._key = None
        self._value = None
        self._effect = None
        self._time_added = None
        self.discriminator = None

        self.key = key
        if value is not None:
            self.value = value
        self.effect = effect
        if time_added is not None:
            self.time_added = time_added

    @property
    def key(self):
        r"""Gets the key of this Taints.

        **参数解释**：键。 **取值范围**：不涉及。

        :return: The key of this Taints.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this Taints.

        **参数解释**：键。 **取值范围**：不涉及。

        :param key: The key of this Taints.
        :type key: str
        """
        self._key = key

    @property
    def value(self):
        r"""Gets the value of this Taints.

        **参数解释**：值。 **取值范围**：不涉及。

        :return: The value of this Taints.
        :rtype: str
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this Taints.

        **参数解释**：值。 **取值范围**：不涉及。

        :param value: The value of this Taints.
        :type value: str
        """
        self._value = value

    @property
    def effect(self):
        r"""Gets the effect of this Taints.

        **参数解释**：作用效果。 **取值范围**：不涉及。

        :return: The effect of this Taints.
        :rtype: str
        """
        return self._effect

    @effect.setter
    def effect(self, effect):
        r"""Sets the effect of this Taints.

        **参数解释**：作用效果。 **取值范围**：不涉及。

        :param effect: The effect of this Taints.
        :type effect: str
        """
        self._effect = effect

    @property
    def time_added(self):
        r"""Gets the time_added of this Taints.

        **参数解释**：添加污点的时间。

        :return: The time_added of this Taints.
        :rtype: datetime
        """
        return self._time_added

    @time_added.setter
    def time_added(self, time_added):
        r"""Sets the time_added of this Taints.

        **参数解释**：添加污点的时间。

        :param time_added: The time_added of this Taints.
        :type time_added: datetime
        """
        self._time_added = time_added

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
        if not isinstance(other, Taints):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
