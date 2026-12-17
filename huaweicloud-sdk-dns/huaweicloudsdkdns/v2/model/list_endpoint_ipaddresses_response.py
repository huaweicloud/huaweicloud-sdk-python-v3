# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListEndpointIpaddressesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ipaddresses': 'list[IpaddressesData]'
    }

    attribute_map = {
        'ipaddresses': 'ipaddresses'
    }

    def __init__(self, ipaddresses=None):
        r"""ListEndpointIpaddressesResponse

        The model defined in huaweicloud sdk

        :param ipaddresses: **参数解释：** 列表数据结构。 该字段为数组，每个元素包含IP地址、子网ID、状态等信息。
        :type ipaddresses: list[:class:`huaweicloudsdkdns.v2.IpaddressesData`]
        """
        
        super().__init__()

        self._ipaddresses = None
        self.discriminator = None

        if ipaddresses is not None:
            self.ipaddresses = ipaddresses

    @property
    def ipaddresses(self):
        r"""Gets the ipaddresses of this ListEndpointIpaddressesResponse.

        **参数解释：** 列表数据结构。 该字段为数组，每个元素包含IP地址、子网ID、状态等信息。

        :return: The ipaddresses of this ListEndpointIpaddressesResponse.
        :rtype: list[:class:`huaweicloudsdkdns.v2.IpaddressesData`]
        """
        return self._ipaddresses

    @ipaddresses.setter
    def ipaddresses(self, ipaddresses):
        r"""Sets the ipaddresses of this ListEndpointIpaddressesResponse.

        **参数解释：** 列表数据结构。 该字段为数组，每个元素包含IP地址、子网ID、状态等信息。

        :param ipaddresses: The ipaddresses of this ListEndpointIpaddressesResponse.
        :type ipaddresses: list[:class:`huaweicloudsdkdns.v2.IpaddressesData`]
        """
        self._ipaddresses = ipaddresses

    def to_dict(self):
        import warnings
        warnings.warn("ListEndpointIpaddressesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListEndpointIpaddressesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
