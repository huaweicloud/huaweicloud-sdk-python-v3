# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClusterInstancesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_instance_details': 'list[ClusterInstanceDetail]',
        'x_request_id': 'str'
    }

    attribute_map = {
        'cluster_instance_details': 'cluster_instance_details',
        'x_request_id': 'X-Request-Id'
    }

    def __init__(self, cluster_instance_details=None, x_request_id=None):
        r"""ListClusterInstancesResponse

        The model defined in huaweicloud sdk

        :param cluster_instance_details: **参数解释**：集群实例明细列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无实例时返回空数组。
        :type cluster_instance_details: list[:class:`huaweicloudsdkcloudtable.v3.ClusterInstanceDetail`]
        :param x_request_id: 
        :type x_request_id: str
        """
        
        super().__init__()

        self._cluster_instance_details = None
        self._x_request_id = None
        self.discriminator = None

        if cluster_instance_details is not None:
            self.cluster_instance_details = cluster_instance_details
        if x_request_id is not None:
            self.x_request_id = x_request_id

    @property
    def cluster_instance_details(self):
        r"""Gets the cluster_instance_details of this ListClusterInstancesResponse.

        **参数解释**：集群实例明细列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无实例时返回空数组。

        :return: The cluster_instance_details of this ListClusterInstancesResponse.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ClusterInstanceDetail`]
        """
        return self._cluster_instance_details

    @cluster_instance_details.setter
    def cluster_instance_details(self, cluster_instance_details):
        r"""Sets the cluster_instance_details of this ListClusterInstancesResponse.

        **参数解释**：集群实例明细列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 0-1024。 **默认取值**：不涉及，无实例时返回空数组。

        :param cluster_instance_details: The cluster_instance_details of this ListClusterInstancesResponse.
        :type cluster_instance_details: list[:class:`huaweicloudsdkcloudtable.v3.ClusterInstanceDetail`]
        """
        self._cluster_instance_details = cluster_instance_details

    @property
    def x_request_id(self):
        r"""Gets the x_request_id of this ListClusterInstancesResponse.

        :return: The x_request_id of this ListClusterInstancesResponse.
        :rtype: str
        """
        return self._x_request_id

    @x_request_id.setter
    def x_request_id(self, x_request_id):
        r"""Sets the x_request_id of this ListClusterInstancesResponse.

        :param x_request_id: The x_request_id of this ListClusterInstancesResponse.
        :type x_request_id: str
        """
        self._x_request_id = x_request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListClusterInstancesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListClusterInstancesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
