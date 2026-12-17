# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowInferServiceExecutionResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'endpoint': 'str',
        'pod_name': 'str',
        'pod_status': 'str',
        'container_name': 'str',
        'namespace': 'str',
        'cluster_token': 'str'
    }

    attribute_map = {
        'endpoint': 'endpoint',
        'pod_name': 'pod_name',
        'pod_status': 'pod_status',
        'container_name': 'container_name',
        'namespace': 'namespace',
        'cluster_token': 'cluster_token'
    }

    def __init__(self, endpoint=None, pod_name=None, pod_status=None, container_name=None, namespace=None, cluster_token=None):
        r"""ShowInferServiceExecutionResponse

        The model defined in huaweicloud sdk

        :param endpoint: **参数解释：** 资源池api-server地址。 **取值范围：** 不涉及。
        :type endpoint: str
        :param pod_name: **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。
        :type pod_name: str
        :param pod_status: **参数解释：** pod状态。 **取值范围：** 不涉及。
        :type pod_status: str
        :param container_name: **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。
        :type container_name: str
        :param namespace: **参数解释：** pod所在的namespace。 **取值范围：** 不涉及。
        :type namespace: str
        :param cluster_token: **参数解释：** 集群所属租户token。 **取值范围：** 不涉及。
        :type cluster_token: str
        """
        
        super().__init__()

        self._endpoint = None
        self._pod_name = None
        self._pod_status = None
        self._container_name = None
        self._namespace = None
        self._cluster_token = None
        self.discriminator = None

        if endpoint is not None:
            self.endpoint = endpoint
        if pod_name is not None:
            self.pod_name = pod_name
        if pod_status is not None:
            self.pod_status = pod_status
        if container_name is not None:
            self.container_name = container_name
        if namespace is not None:
            self.namespace = namespace
        if cluster_token is not None:
            self.cluster_token = cluster_token

    @property
    def endpoint(self):
        r"""Gets the endpoint of this ShowInferServiceExecutionResponse.

        **参数解释：** 资源池api-server地址。 **取值范围：** 不涉及。

        :return: The endpoint of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._endpoint

    @endpoint.setter
    def endpoint(self, endpoint):
        r"""Sets the endpoint of this ShowInferServiceExecutionResponse.

        **参数解释：** 资源池api-server地址。 **取值范围：** 不涉及。

        :param endpoint: The endpoint of this ShowInferServiceExecutionResponse.
        :type endpoint: str
        """
        self._endpoint = endpoint

    @property
    def pod_name(self):
        r"""Gets the pod_name of this ShowInferServiceExecutionResponse.

        **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。

        :return: The pod_name of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._pod_name

    @pod_name.setter
    def pod_name(self, pod_name):
        r"""Sets the pod_name of this ShowInferServiceExecutionResponse.

        **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。

        :param pod_name: The pod_name of this ShowInferServiceExecutionResponse.
        :type pod_name: str
        """
        self._pod_name = pod_name

    @property
    def pod_status(self):
        r"""Gets the pod_status of this ShowInferServiceExecutionResponse.

        **参数解释：** pod状态。 **取值范围：** 不涉及。

        :return: The pod_status of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._pod_status

    @pod_status.setter
    def pod_status(self, pod_status):
        r"""Sets the pod_status of this ShowInferServiceExecutionResponse.

        **参数解释：** pod状态。 **取值范围：** 不涉及。

        :param pod_status: The pod_status of this ShowInferServiceExecutionResponse.
        :type pod_status: str
        """
        self._pod_status = pod_status

    @property
    def container_name(self):
        r"""Gets the container_name of this ShowInferServiceExecutionResponse.

        **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。

        :return: The container_name of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._container_name

    @container_name.setter
    def container_name(self, container_name):
        r"""Sets the container_name of this ShowInferServiceExecutionResponse.

        **参数解释：** 待登录的容器名。 **取值范围：** 不涉及。

        :param container_name: The container_name of this ShowInferServiceExecutionResponse.
        :type container_name: str
        """
        self._container_name = container_name

    @property
    def namespace(self):
        r"""Gets the namespace of this ShowInferServiceExecutionResponse.

        **参数解释：** pod所在的namespace。 **取值范围：** 不涉及。

        :return: The namespace of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this ShowInferServiceExecutionResponse.

        **参数解释：** pod所在的namespace。 **取值范围：** 不涉及。

        :param namespace: The namespace of this ShowInferServiceExecutionResponse.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def cluster_token(self):
        r"""Gets the cluster_token of this ShowInferServiceExecutionResponse.

        **参数解释：** 集群所属租户token。 **取值范围：** 不涉及。

        :return: The cluster_token of this ShowInferServiceExecutionResponse.
        :rtype: str
        """
        return self._cluster_token

    @cluster_token.setter
    def cluster_token(self, cluster_token):
        r"""Sets the cluster_token of this ShowInferServiceExecutionResponse.

        **参数解释：** 集群所属租户token。 **取值范围：** 不涉及。

        :param cluster_token: The cluster_token of this ShowInferServiceExecutionResponse.
        :type cluster_token: str
        """
        self._cluster_token = cluster_token

    def to_dict(self):
        import warnings
        warnings.warn("ShowInferServiceExecutionResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowInferServiceExecutionResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
