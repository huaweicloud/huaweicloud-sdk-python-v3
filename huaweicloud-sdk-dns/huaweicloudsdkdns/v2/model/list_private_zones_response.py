# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListPrivateZonesResponse(SdkResponse):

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
        'zones': 'list[PrivateZoneResp]',
        'page_info': 'PageInfo'
    }

    attribute_map = {
        'links': 'links',
        'metadata': 'metadata',
        'zones': 'zones',
        'page_info': 'page_info'
    }

    def __init__(self, links=None, metadata=None, zones=None, page_info=None):
        r"""ListPrivateZonesResponse

        The model defined in huaweicloud sdk

        :param links: 
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        :param metadata: 
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        :param zones: **参数解释：** 域名列表信息。 该字段为数组，每个元素包含域名ID、名称、类型及状态等。
        :type zones: list[:class:`huaweicloudsdkdns.v2.PrivateZoneResp`]
        :param page_info: 
        :type page_info: :class:`huaweicloudsdkdns.v2.PageInfo`
        """
        
        super().__init__()

        self._links = None
        self._metadata = None
        self._zones = None
        self._page_info = None
        self.discriminator = None

        if links is not None:
            self.links = links
        if metadata is not None:
            self.metadata = metadata
        if zones is not None:
            self.zones = zones
        if page_info is not None:
            self.page_info = page_info

    @property
    def links(self):
        r"""Gets the links of this ListPrivateZonesResponse.

        :return: The links of this ListPrivateZonesResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        return self._links

    @links.setter
    def links(self, links):
        r"""Sets the links of this ListPrivateZonesResponse.

        :param links: The links of this ListPrivateZonesResponse.
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        self._links = links

    @property
    def metadata(self):
        r"""Gets the metadata of this ListPrivateZonesResponse.

        :return: The metadata of this ListPrivateZonesResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ListPrivateZonesResponse.

        :param metadata: The metadata of this ListPrivateZonesResponse.
        :type metadata: :class:`huaweicloudsdkdns.v2.Metadata`
        """
        self._metadata = metadata

    @property
    def zones(self):
        r"""Gets the zones of this ListPrivateZonesResponse.

        **参数解释：** 域名列表信息。 该字段为数组，每个元素包含域名ID、名称、类型及状态等。

        :return: The zones of this ListPrivateZonesResponse.
        :rtype: list[:class:`huaweicloudsdkdns.v2.PrivateZoneResp`]
        """
        return self._zones

    @zones.setter
    def zones(self, zones):
        r"""Sets the zones of this ListPrivateZonesResponse.

        **参数解释：** 域名列表信息。 该字段为数组，每个元素包含域名ID、名称、类型及状态等。

        :param zones: The zones of this ListPrivateZonesResponse.
        :type zones: list[:class:`huaweicloudsdkdns.v2.PrivateZoneResp`]
        """
        self._zones = zones

    @property
    def page_info(self):
        r"""Gets the page_info of this ListPrivateZonesResponse.

        :return: The page_info of this ListPrivateZonesResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListPrivateZonesResponse.

        :param page_info: The page_info of this ListPrivateZonesResponse.
        :type page_info: :class:`huaweicloudsdkdns.v2.PageInfo`
        """
        self._page_info = page_info

    def to_dict(self):
        import warnings
        warnings.warn("ListPrivateZonesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListPrivateZonesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
