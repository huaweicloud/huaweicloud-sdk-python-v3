# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClusterStatisticsResponse(SdkResponse):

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
        'cluster_statistics': 'list[ClusterStatistics]'
    }

    attribute_map = {
        'page_info': 'page_info',
        'cluster_statistics': 'cluster_statistics'
    }

    def __init__(self, page_info=None, cluster_statistics=None):
        r"""ListClusterStatisticsResponse

        The model defined in huaweicloud sdk

        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        :param cluster_statistics: **参数解释**: 集群资源统计信息列表。 **取值范围**: 不涉及 
        :type cluster_statistics: list[:class:`huaweicloudsdkaics.v2.ClusterStatistics`]
        """
        
        super().__init__()

        self._page_info = None
        self._cluster_statistics = None
        self.discriminator = None

        if page_info is not None:
            self.page_info = page_info
        if cluster_statistics is not None:
            self.cluster_statistics = cluster_statistics

    @property
    def page_info(self):
        r"""Gets the page_info of this ListClusterStatisticsResponse.

        :return: The page_info of this ListClusterStatisticsResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListClusterStatisticsResponse.

        :param page_info: The page_info of this ListClusterStatisticsResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    @property
    def cluster_statistics(self):
        r"""Gets the cluster_statistics of this ListClusterStatisticsResponse.

        **参数解释**: 集群资源统计信息列表。 **取值范围**: 不涉及 

        :return: The cluster_statistics of this ListClusterStatisticsResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.ClusterStatistics`]
        """
        return self._cluster_statistics

    @cluster_statistics.setter
    def cluster_statistics(self, cluster_statistics):
        r"""Sets the cluster_statistics of this ListClusterStatisticsResponse.

        **参数解释**: 集群资源统计信息列表。 **取值范围**: 不涉及 

        :param cluster_statistics: The cluster_statistics of this ListClusterStatisticsResponse.
        :type cluster_statistics: list[:class:`huaweicloudsdkaics.v2.ClusterStatistics`]
        """
        self._cluster_statistics = cluster_statistics

    def to_dict(self):
        import warnings
        warnings.warn("ListClusterStatisticsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListClusterStatisticsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
