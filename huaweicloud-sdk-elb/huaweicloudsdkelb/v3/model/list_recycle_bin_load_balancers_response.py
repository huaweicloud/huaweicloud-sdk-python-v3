# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListRecycleBinLoadBalancersResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'loadbalancers': 'list[RecycleLoadBalancer]',
        'page_info': 'PageInfo',
        'request_id': 'str'
    }

    attribute_map = {
        'loadbalancers': 'loadbalancers',
        'page_info': 'page_info',
        'request_id': 'request_id'
    }

    def __init__(self, loadbalancers=None, page_info=None, request_id=None):
        r"""ListRecycleBinLoadBalancersResponse

        The model defined in huaweicloud sdk

        :param loadbalancers: **参数解释**： 回收站中的弹性负载均衡器实例列表。  **取值范围**： 不涉及
        :type loadbalancers: list[:class:`huaweicloudsdkelb.v3.RecycleLoadBalancer`]
        :param page_info: 
        :type page_info: :class:`huaweicloudsdkelb.v3.PageInfo`
        :param request_id: **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。
        :type request_id: str
        """
        
        super().__init__()

        self._loadbalancers = None
        self._page_info = None
        self._request_id = None
        self.discriminator = None

        if loadbalancers is not None:
            self.loadbalancers = loadbalancers
        if page_info is not None:
            self.page_info = page_info
        if request_id is not None:
            self.request_id = request_id

    @property
    def loadbalancers(self):
        r"""Gets the loadbalancers of this ListRecycleBinLoadBalancersResponse.

        **参数解释**： 回收站中的弹性负载均衡器实例列表。  **取值范围**： 不涉及

        :return: The loadbalancers of this ListRecycleBinLoadBalancersResponse.
        :rtype: list[:class:`huaweicloudsdkelb.v3.RecycleLoadBalancer`]
        """
        return self._loadbalancers

    @loadbalancers.setter
    def loadbalancers(self, loadbalancers):
        r"""Sets the loadbalancers of this ListRecycleBinLoadBalancersResponse.

        **参数解释**： 回收站中的弹性负载均衡器实例列表。  **取值范围**： 不涉及

        :param loadbalancers: The loadbalancers of this ListRecycleBinLoadBalancersResponse.
        :type loadbalancers: list[:class:`huaweicloudsdkelb.v3.RecycleLoadBalancer`]
        """
        self._loadbalancers = loadbalancers

    @property
    def page_info(self):
        r"""Gets the page_info of this ListRecycleBinLoadBalancersResponse.

        :return: The page_info of this ListRecycleBinLoadBalancersResponse.
        :rtype: :class:`huaweicloudsdkelb.v3.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListRecycleBinLoadBalancersResponse.

        :param page_info: The page_info of this ListRecycleBinLoadBalancersResponse.
        :type page_info: :class:`huaweicloudsdkelb.v3.PageInfo`
        """
        self._page_info = page_info

    @property
    def request_id(self):
        r"""Gets the request_id of this ListRecycleBinLoadBalancersResponse.

        **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。

        :return: The request_id of this ListRecycleBinLoadBalancersResponse.
        :rtype: str
        """
        return self._request_id

    @request_id.setter
    def request_id(self, request_id):
        r"""Sets the request_id of this ListRecycleBinLoadBalancersResponse.

        **参数解释**： 请求ID。  **取值范围**： 由数字、小写字母和中划线（-）组成的字符串，自动生成。

        :param request_id: The request_id of this ListRecycleBinLoadBalancersResponse.
        :type request_id: str
        """
        self._request_id = request_id

    def to_dict(self):
        import warnings
        warnings.warn("ListRecycleBinLoadBalancersResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListRecycleBinLoadBalancersResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
