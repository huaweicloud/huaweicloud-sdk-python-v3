# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListNodeHealthResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'node_health': 'list[NodeHealthView]',
        'page_info': 'PageInfo'
    }

    attribute_map = {
        'node_health': 'node_health',
        'page_info': 'page_info'
    }

    def __init__(self, node_health=None, page_info=None):
        r"""ListNodeHealthResponse

        The model defined in huaweicloud sdk

        :param node_health: **参数解释**: 节点健康状态列表。 **取值范围**: 不涉及。 
        :type node_health: list[:class:`huaweicloudsdkaics.v2.NodeHealthView`]
        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        
        super().__init__()

        self._node_health = None
        self._page_info = None
        self.discriminator = None

        if node_health is not None:
            self.node_health = node_health
        if page_info is not None:
            self.page_info = page_info

    @property
    def node_health(self):
        r"""Gets the node_health of this ListNodeHealthResponse.

        **参数解释**: 节点健康状态列表。 **取值范围**: 不涉及。 

        :return: The node_health of this ListNodeHealthResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.NodeHealthView`]
        """
        return self._node_health

    @node_health.setter
    def node_health(self, node_health):
        r"""Sets the node_health of this ListNodeHealthResponse.

        **参数解释**: 节点健康状态列表。 **取值范围**: 不涉及。 

        :param node_health: The node_health of this ListNodeHealthResponse.
        :type node_health: list[:class:`huaweicloudsdkaics.v2.NodeHealthView`]
        """
        self._node_health = node_health

    @property
    def page_info(self):
        r"""Gets the page_info of this ListNodeHealthResponse.

        :return: The page_info of this ListNodeHealthResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListNodeHealthResponse.

        :param page_info: The page_info of this ListNodeHealthResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    def to_dict(self):
        import warnings
        warnings.warn("ListNodeHealthResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListNodeHealthResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
