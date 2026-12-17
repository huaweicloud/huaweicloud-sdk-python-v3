# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CpuResource:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'quantity': 'float'
    }

    attribute_map = {
        'quantity': 'quantity'
    }

    def __init__(self, quantity=None):
        r"""CpuResource

        The model defined in huaweicloud sdk

        :param quantity: **参数解释：** CPU 核数。 **取值范围：** 不涉及。
        :type quantity: float
        """
        
        

        self._quantity = None
        self.discriminator = None

        if quantity is not None:
            self.quantity = quantity

    @property
    def quantity(self):
        r"""Gets the quantity of this CpuResource.

        **参数解释：** CPU 核数。 **取值范围：** 不涉及。

        :return: The quantity of this CpuResource.
        :rtype: float
        """
        return self._quantity

    @quantity.setter
    def quantity(self, quantity):
        r"""Sets the quantity of this CpuResource.

        **参数解释：** CPU 核数。 **取值范围：** 不涉及。

        :param quantity: The quantity of this CpuResource.
        :type quantity: float
        """
        self._quantity = quantity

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
        if not isinstance(other, CpuResource):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
