# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListHyperGroupsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'page_info': 'PageInfo',
        'hyper_groups': 'list[HyperGroup]'
    }

    attribute_map = {
        'page_info': 'page_info',
        'hyper_groups': 'hyper_groups'
    }

    def __init__(self, page_info=None, hyper_groups=None):
        r"""ListHyperGroupsResponse

        The model defined in huaweicloud sdk

        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        :param hyper_groups: **参数解释**: 超节点组列表。 
        :type hyper_groups: list[:class:`huaweicloudsdkaics.v2.HyperGroup`]
        """
        
        super().__init__()

        self._page_info = None
        self._hyper_groups = None
        self.discriminator = None

        if page_info is not None:
            self.page_info = page_info
        if hyper_groups is not None:
            self.hyper_groups = hyper_groups

    @property
    def page_info(self):
        r"""Gets the page_info of this ListHyperGroupsResponse.

        :return: The page_info of this ListHyperGroupsResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListHyperGroupsResponse.

        :param page_info: The page_info of this ListHyperGroupsResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    @property
    def hyper_groups(self):
        r"""Gets the hyper_groups of this ListHyperGroupsResponse.

        **参数解释**: 超节点组列表。 

        :return: The hyper_groups of this ListHyperGroupsResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.HyperGroup`]
        """
        return self._hyper_groups

    @hyper_groups.setter
    def hyper_groups(self, hyper_groups):
        r"""Sets the hyper_groups of this ListHyperGroupsResponse.

        **参数解释**: 超节点组列表。 

        :param hyper_groups: The hyper_groups of this ListHyperGroupsResponse.
        :type hyper_groups: list[:class:`huaweicloudsdkaics.v2.HyperGroup`]
        """
        self._hyper_groups = hyper_groups

    def to_dict(self):
        import warnings
        warnings.warn("ListHyperGroupsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListHyperGroupsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
