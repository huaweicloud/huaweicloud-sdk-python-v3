# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAvailableManagementIpCidrResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'available_cidr_options': 'list[str]'
    }

    attribute_map = {
        'available_cidr_options': 'available_cidr_options'
    }

    def __init__(self, available_cidr_options=None):
        r"""ListAvailableManagementIpCidrResponse

        The model defined in huaweicloud sdk

        :param available_cidr_options: 可用管理IP网段列表。
        :type available_cidr_options: list[str]
        """
        
        super().__init__()

        self._available_cidr_options = None
        self.discriminator = None

        if available_cidr_options is not None:
            self.available_cidr_options = available_cidr_options

    @property
    def available_cidr_options(self):
        r"""Gets the available_cidr_options of this ListAvailableManagementIpCidrResponse.

        可用管理IP网段列表。

        :return: The available_cidr_options of this ListAvailableManagementIpCidrResponse.
        :rtype: list[str]
        """
        return self._available_cidr_options

    @available_cidr_options.setter
    def available_cidr_options(self, available_cidr_options):
        r"""Sets the available_cidr_options of this ListAvailableManagementIpCidrResponse.

        可用管理IP网段列表。

        :param available_cidr_options: The available_cidr_options of this ListAvailableManagementIpCidrResponse.
        :type available_cidr_options: list[str]
        """
        self._available_cidr_options = available_cidr_options

    def to_dict(self):
        import warnings
        warnings.warn("ListAvailableManagementIpCidrResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ListAvailableManagementIpCidrResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
