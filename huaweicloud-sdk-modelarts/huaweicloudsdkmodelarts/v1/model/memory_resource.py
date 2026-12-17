# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class MemoryResource:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'quantity': 'float',
        'unit': 'str'
    }

    attribute_map = {
        'quantity': 'quantity',
        'unit': 'unit'
    }

    def __init__(self, quantity=None, unit=None):
        r"""MemoryResource

        The model defined in huaweicloud sdk

        :param quantity: **参数解释：** 内存数量。 **取值范围：** 不涉及。
        :type quantity: float
        :param unit: **参数解释：** 内存单位。 **取值范围：** 不涉及。
        :type unit: str
        """
        
        

        self._quantity = None
        self._unit = None
        self.discriminator = None

        if quantity is not None:
            self.quantity = quantity
        if unit is not None:
            self.unit = unit

    @property
    def quantity(self):
        r"""Gets the quantity of this MemoryResource.

        **参数解释：** 内存数量。 **取值范围：** 不涉及。

        :return: The quantity of this MemoryResource.
        :rtype: float
        """
        return self._quantity

    @quantity.setter
    def quantity(self, quantity):
        r"""Sets the quantity of this MemoryResource.

        **参数解释：** 内存数量。 **取值范围：** 不涉及。

        :param quantity: The quantity of this MemoryResource.
        :type quantity: float
        """
        self._quantity = quantity

    @property
    def unit(self):
        r"""Gets the unit of this MemoryResource.

        **参数解释：** 内存单位。 **取值范围：** 不涉及。

        :return: The unit of this MemoryResource.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this MemoryResource.

        **参数解释：** 内存单位。 **取值范围：** 不涉及。

        :param unit: The unit of this MemoryResource.
        :type unit: str
        """
        self._unit = unit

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
        if not isinstance(other, MemoryResource):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
