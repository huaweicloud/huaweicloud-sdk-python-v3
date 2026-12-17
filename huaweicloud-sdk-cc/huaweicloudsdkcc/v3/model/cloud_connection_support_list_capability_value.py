# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CloudConnectionSupportListCapabilityValue:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'support_list': 'list[str]'
    }

    attribute_map = {
        'support_list': 'support_list'
    }

    def __init__(self, support_list=None):
        r"""CloudConnectionSupportListCapabilityValue

        The model defined in huaweicloud sdk

        :param support_list: 租户支持的列表。
        :type support_list: list[str]
        """
        
        

        self._support_list = None
        self.discriminator = None

        self.support_list = support_list

    @property
    def support_list(self):
        r"""Gets the support_list of this CloudConnectionSupportListCapabilityValue.

        租户支持的列表。

        :return: The support_list of this CloudConnectionSupportListCapabilityValue.
        :rtype: list[str]
        """
        return self._support_list

    @support_list.setter
    def support_list(self, support_list):
        r"""Sets the support_list of this CloudConnectionSupportListCapabilityValue.

        租户支持的列表。

        :param support_list: The support_list of this CloudConnectionSupportListCapabilityValue.
        :type support_list: list[str]
        """
        self._support_list = support_list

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
        if not isinstance(other, CloudConnectionSupportListCapabilityValue):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
