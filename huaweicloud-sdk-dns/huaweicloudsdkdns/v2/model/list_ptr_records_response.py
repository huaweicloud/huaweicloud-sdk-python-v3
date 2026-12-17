# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListPtrRecordsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'links': 'PageLink',
        'metadata': 'Metadata',
        'floatingips': 'list[ListPtrRecordsFloatingResp]'
    }

    attribute_map = {
        'links': 'links',
        'metadata': 'metadata',
        'floatingips': 'floatingips'
    }

    def __init__(self, links=None, metadata=None, floatingips=None):
        r"""ListPtrRecordsResponse

        The model defined in huaweicloud sdk

        :param links: 
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        :param metadata: 
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        :param floatingips: **参数解释：** 弹性公网IP的反向解析记录列表，该字段为数组，每个元素包含反向解析记录ID、反向解析记录域名、描述及TTL等字段。
        :type floatingips: list[:class:`huaweicloudsdkdns.v2.ListPtrRecordsFloatingResp`]
        """
        
        super().__init__()

        self._links = None
        self._metadata = None
        self._floatingips = None
        self.discriminator = None

        if links is not None:
            self.links = links
        if metadata is not None:
            self.metadata = metadata
        if floatingips is not None:
            self.floatingips = floatingips

    @property
    def links(self):
        r"""Gets the links of this ListPtrRecordsResponse.

        :return: The links of this ListPtrRecordsResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        return self._links

    @links.setter
    def links(self, links):
        r"""Sets the links of this ListPtrRecordsResponse.

        :param links: The links of this ListPtrRecordsResponse.
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        self._links = links

    @property
    def metadata(self):
        r"""Gets the metadata of this ListPtrRecordsResponse.

        :return: The metadata of this ListPtrRecordsResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ListPtrRecordsResponse.

        :param metadata: The metadata of this ListPtrRecordsResponse.
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        self._metadata = metadata

    @property
    def floatingips(self):
        r"""Gets the floatingips of this ListPtrRecordsResponse.

        **参数解释：** 弹性公网IP的反向解析记录列表，该字段为数组，每个元素包含反向解析记录ID、反向解析记录域名、描述及TTL等字段。

        :return: The floatingips of this ListPtrRecordsResponse.
        :rtype: list[:class:`huaweicloudsdkdns.v2.ListPtrRecordsFloatingResp`]
        """
        return self._floatingips

    @floatingips.setter
    def floatingips(self, floatingips):
        r"""Sets the floatingips of this ListPtrRecordsResponse.

        **参数解释：** 弹性公网IP的反向解析记录列表，该字段为数组，每个元素包含反向解析记录ID、反向解析记录域名、描述及TTL等字段。

        :param floatingips: The floatingips of this ListPtrRecordsResponse.
        :type floatingips: list[:class:`huaweicloudsdkdns.v2.ListPtrRecordsFloatingResp`]
        """
        self._floatingips = floatingips

    def to_dict(self):
        import warnings
        warnings.warn("ListPtrRecordsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListPtrRecordsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
