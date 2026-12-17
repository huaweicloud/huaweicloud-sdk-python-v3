# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClickHouseShardsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'node_info': 'list[ClickHouseNodeInfoBody]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'node_info': 'node_info',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, node_info=None, x_request_id=None):
        r"""ListClickHouseShardsResponse

        The model defined in huaweicloud sdk

        :param node_info: **参数解释**：逻辑集群节点信息列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无数据时返回空数组。
        :type node_info: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseNodeInfoBody`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._node_info = None
        self._x_request_id = None
        self.discriminator = None

        if node_info is not None:
            self.node_info = node_info
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def node_info(self):
        r"""Gets the node_info of this ListClickHouseShardsResponse.

        **参数解释**：逻辑集群节点信息列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无数据时返回空数组。

        :return: The node_info of this ListClickHouseShardsResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseNodeInfoBody`]
        """
        return self._node_info

    @node_info.setter
    def node_info(self, node_info):
        r"""Sets the node_info of this ListClickHouseShardsResponse.

        **参数解释**：逻辑集群节点信息列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无数据时返回空数组。

        :param node_info: The node_info of this ListClickHouseShardsResponse.
        :type node_info: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseNodeInfoBody`]
        """
        self._node_info = node_info

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListClickHouseShardsResponse.

        :return: The x_request_id of this ListClickHouseShardsResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListClickHouseShardsResponse.

        :param x_request_id: The x_request_id of this ListClickHouseShardsResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListClickHouseShardsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListClickHouseShardsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
