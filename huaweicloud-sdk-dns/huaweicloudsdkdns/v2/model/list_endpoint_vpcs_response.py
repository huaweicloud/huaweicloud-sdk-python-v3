# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListEndpointVpcsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'vpcs': 'list[VpcsData]',
        'metadata': 'Metadata'
    }

    attribute_map = {
        'vpcs': 'vpcs',
        'metadata': 'metadata'
    }

    def __init__(self, vpcs=None, metadata=None):
        r"""ListEndpointVpcsResponse

        The model defined in huaweicloud sdk

        :param vpcs: **参数解释：** 终端节点VPC列表。 该字段为数组，每个元素包含VPC ID及入站/出站终端节点数量。
        :type vpcs: list[:class:`huaweicloudsdkdns.v2.VpcsData`]
        :param metadata: 
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        
        super().__init__()

        self._vpcs = None
        self._metadata = None
        self.discriminator = None

        if vpcs is not None:
            self.vpcs = vpcs
        if metadata is not None:
            self.metadata = metadata

    @property
    def vpcs(self):
        r"""Gets the vpcs of this ListEndpointVpcsResponse.

        **参数解释：** 终端节点VPC列表。 该字段为数组，每个元素包含VPC ID及入站/出站终端节点数量。

        :return: The vpcs of this ListEndpointVpcsResponse.
        :rtype: list[:class:`huaweicloudsdkdns.v2.VpcsData`]
        """
        return self._vpcs

    @vpcs.setter
    def vpcs(self, vpcs):
        r"""Sets the vpcs of this ListEndpointVpcsResponse.

        **参数解释：** 终端节点VPC列表。 该字段为数组，每个元素包含VPC ID及入站/出站终端节点数量。

        :param vpcs: The vpcs of this ListEndpointVpcsResponse.
        :type vpcs: list[:class:`huaweicloudsdkdns.v2.VpcsData`]
        """
        self._vpcs = vpcs

    @property
    def metadata(self):
        r"""Gets the metadata of this ListEndpointVpcsResponse.

        :return: The metadata of this ListEndpointVpcsResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ListEndpointVpcsResponse.

        :param metadata: The metadata of this ListEndpointVpcsResponse.
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        self._metadata = metadata

    def to_dict(self):
        import warnings
        warnings.warn("ListEndpointVpcsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListEndpointVpcsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
