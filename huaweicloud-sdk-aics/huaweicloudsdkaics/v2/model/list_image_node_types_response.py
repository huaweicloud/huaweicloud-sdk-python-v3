# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListImageNodeTypesResponse(SdkResponse):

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
        'node_type_ids': 'list[str]'
    }

    attribute_map = {
        'page_info': 'page_info',
        'node_type_ids': 'node_type_ids'
    }

    def __init__(self, page_info=None, node_type_ids=None):
        r"""ListImageNodeTypesResponse

        The model defined in huaweicloud sdk

        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        :param node_type_ids: **参数解释**: 镜像支持的节点规格ID列表。该参数用于描述镜像可运行的节点规格ID，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的节点规格数量。 **默认取值**: 不涉及，以实际关联的数量为准。 
        :type node_type_ids: list[str]
        """
        
        super().__init__()

        self._page_info = None
        self._node_type_ids = None
        self.discriminator = None

        if page_info is not None:
            self.page_info = page_info
        if node_type_ids is not None:
            self.node_type_ids = node_type_ids

    @property
    def page_info(self):
        r"""Gets the page_info of this ListImageNodeTypesResponse.

        :return: The page_info of this ListImageNodeTypesResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListImageNodeTypesResponse.

        :param page_info: The page_info of this ListImageNodeTypesResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    @property
    def node_type_ids(self):
        r"""Gets the node_type_ids of this ListImageNodeTypesResponse.

        **参数解释**: 镜像支持的节点规格ID列表。该参数用于描述镜像可运行的节点规格ID，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的节点规格数量。 **默认取值**: 不涉及，以实际关联的数量为准。 

        :return: The node_type_ids of this ListImageNodeTypesResponse.
        :rtype: list[str]
        """
        return self._node_type_ids

    @node_type_ids.setter
    def node_type_ids(self, node_type_ids):
        r"""Sets the node_type_ids of this ListImageNodeTypesResponse.

        **参数解释**: 镜像支持的节点规格ID列表。该参数用于描述镜像可运行的节点规格ID，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的节点规格数量。 **默认取值**: 不涉及，以实际关联的数量为准。 

        :param node_type_ids: The node_type_ids of this ListImageNodeTypesResponse.
        :type node_type_ids: list[str]
        """
        self._node_type_ids = node_type_ids

    def to_dict(self):
        import warnings
        warnings.warn("ListImageNodeTypesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListImageNodeTypesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
