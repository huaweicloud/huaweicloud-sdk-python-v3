# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowNodeResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'name': 'str',
        'node_type': 'str',
        'keypair_name': 'str',
        'availability_zone_id': 'str',
        'cluster_id': 'str',
        'hyper_group_id': 'str',
        'hypernode_id': 'str',
        'status': 'str',
        'status_reason': 'str',
        'frozen_status': 'list[str]',
        'network_interfaces': 'list[NodeNetworkInterface]',
        'market_info': 'NodeResponseBodyMarketInfo',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'provider_resource_info': 'ProviderResourceInfo',
        'volumes': 'list[Volume]',
        'tags': 'list[TagKv]',
        'image_id': 'str',
        'slice_index': 'int',
        'arch': 'ArchEnum',
        'generation': 'GenerationEnum',
        'metadata': 'list[Metadata]'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'node_type': 'node_type',
        'keypair_name': 'keypair_name',
        'availability_zone_id': 'availability_zone_id',
        'cluster_id': 'cluster_id',
        'hyper_group_id': 'hyper_group_id',
        'hypernode_id': 'hypernode_id',
        'status': 'status',
        'status_reason': 'status_reason',
        'frozen_status': 'frozen_status',
        'network_interfaces': 'network_interfaces',
        'market_info': 'market_info',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'provider_resource_info': 'provider_resource_info',
        'volumes': 'volumes',
        'tags': 'tags',
        'image_id': 'image_id',
        'slice_index': 'slice_index',
        'arch': 'arch',
        'generation': 'generation',
        'metadata': 'metadata'
    }

    def __init__(self, id=None, name=None, node_type=None, keypair_name=None, availability_zone_id=None, cluster_id=None, hyper_group_id=None, hypernode_id=None, status=None, status_reason=None, frozen_status=None, network_interfaces=None, market_info=None, created_at=None, updated_at=None, provider_resource_info=None, volumes=None, tags=None, image_id=None, slice_index=None, arch=None, generation=None, metadata=None):
        r"""ShowNodeResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释** : 节点ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type id: str
        :param name: **参数解释** : 实例名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type name: str
        :param node_type: **参数解释** : 节点规格ID。 **取值范围** : 长度1-128。 
        :type node_type: str
        :param keypair_name: **参数解释** : 密钥对名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type keypair_name: str
        :param availability_zone_id: **参数解释** : 可用区信息。 **取值范围** : 只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type availability_zone_id: str
        :param cluster_id: **参数解释** : 集群ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type cluster_id: str
        :param hyper_group_id: **参数解释** : 超节点组ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hyper_group_id: str
        :param hypernode_id: **参数解释** : 服务器所属的超节点资源ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hypernode_id: str
        :param status: **参数解释**: 节点状态。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - TERMINATED：节点已删除。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。 
        :type status: str
        :param status_reason: **参数解释** : 节点处于中间态或错误状态时的原因说明，正常状态时为空。 **取值范围** : 最长256字符。 
        :type status_reason: str
        :param frozen_status: **参数解释**: 冻结状态，非冻结状态时此状态值为空。 **取值范围**:  - ARREAR,DELETABLE：处于欠费冻结可删除状态。 - POLICE,UNDELETABLE：处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE：处于违规冻结可删除状态。 
        :type frozen_status: list[str]
        :param network_interfaces: **参数解释** : VPC网口信息。 **取值范围** : 不涉及。 
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterface`]
        :param market_info: 
        :type market_info: :class:`huaweicloudsdkaics.v2.NodeResponseBodyMarketInfo`
        :param created_at: **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type created_at: datetime
        :param updated_at: **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type updated_at: datetime
        :param provider_resource_info: 
        :type provider_resource_info: :class:`huaweicloudsdkaics.v2.ProviderResourceInfo`
        :param volumes: **参数解释** : 节点服务器磁盘信息。 **取值范围** : 不涉及。 
        :type volumes: list[:class:`huaweicloudsdkaics.v2.Volume`]
        :param tags: **参数解释** : 租户标签。 **取值范围** : 不涉及。 
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        :param image_id: **参数解释** : 服务器镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type image_id: str
        :param slice_index: **参数解释**: 超节点下节点的切片索引id，相同的索引id表示节点在同一个切片内。 **取值范围**: 不涉及。 
        :type slice_index: int
        :param arch: 
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        :param generation: 
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        :param metadata: **参数解释**: 节点元数据。 **取值范围**: 不涉及。 
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        
        super().__init__()

        self._id = None
        self._name = None
        self._node_type = None
        self._keypair_name = None
        self._availability_zone_id = None
        self._cluster_id = None
        self._hyper_group_id = None
        self._hypernode_id = None
        self._status = None
        self._status_reason = None
        self._frozen_status = None
        self._network_interfaces = None
        self._market_info = None
        self._created_at = None
        self._updated_at = None
        self._provider_resource_info = None
        self._volumes = None
        self._tags = None
        self._image_id = None
        self._slice_index = None
        self._arch = None
        self._generation = None
        self._metadata = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if node_type is not None:
            self.node_type = node_type
        if keypair_name is not None:
            self.keypair_name = keypair_name
        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        if status is not None:
            self.status = status
        if status_reason is not None:
            self.status_reason = status_reason
        if frozen_status is not None:
            self.frozen_status = frozen_status
        if network_interfaces is not None:
            self.network_interfaces = network_interfaces
        if market_info is not None:
            self.market_info = market_info
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if provider_resource_info is not None:
            self.provider_resource_info = provider_resource_info
        if volumes is not None:
            self.volumes = volumes
        if tags is not None:
            self.tags = tags
        if image_id is not None:
            self.image_id = image_id
        if slice_index is not None:
            self.slice_index = slice_index
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if metadata is not None:
            self.metadata = metadata

    @property
    def id(self):
        r"""Gets the id of this ShowNodeResponse.

        **参数解释** : 节点ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The id of this ShowNodeResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowNodeResponse.

        **参数解释** : 节点ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param id: The id of this ShowNodeResponse.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ShowNodeResponse.

        **参数解释** : 实例名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The name of this ShowNodeResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ShowNodeResponse.

        **参数解释** : 实例名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param name: The name of this ShowNodeResponse.
        :type name: str
        """
        self._name = name

    @property
    def node_type(self):
        r"""Gets the node_type of this ShowNodeResponse.

        **参数解释** : 节点规格ID。 **取值范围** : 长度1-128。 

        :return: The node_type of this ShowNodeResponse.
        :rtype: str
        """
        return self._node_type

    @node_type.setter
    def node_type(self, node_type):
        r"""Sets the node_type of this ShowNodeResponse.

        **参数解释** : 节点规格ID。 **取值范围** : 长度1-128。 

        :param node_type: The node_type of this ShowNodeResponse.
        :type node_type: str
        """
        self._node_type = node_type

    @property
    def keypair_name(self):
        r"""Gets the keypair_name of this ShowNodeResponse.

        **参数解释** : 密钥对名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The keypair_name of this ShowNodeResponse.
        :rtype: str
        """
        return self._keypair_name

    @keypair_name.setter
    def keypair_name(self, keypair_name):
        r"""Sets the keypair_name of this ShowNodeResponse.

        **参数解释** : 密钥对名称。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param keypair_name: The keypair_name of this ShowNodeResponse.
        :type keypair_name: str
        """
        self._keypair_name = keypair_name

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this ShowNodeResponse.

        **参数解释** : 可用区信息。 **取值范围** : 只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The availability_zone_id of this ShowNodeResponse.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this ShowNodeResponse.

        **参数解释** : 可用区信息。 **取值范围** : 只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param availability_zone_id: The availability_zone_id of this ShowNodeResponse.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ShowNodeResponse.

        **参数解释** : 集群ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The cluster_id of this ShowNodeResponse.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ShowNodeResponse.

        **参数解释** : 集群ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param cluster_id: The cluster_id of this ShowNodeResponse.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this ShowNodeResponse.

        **参数解释** : 超节点组ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hyper_group_id of this ShowNodeResponse.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this ShowNodeResponse.

        **参数解释** : 超节点组ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hyper_group_id: The hyper_group_id of this ShowNodeResponse.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ShowNodeResponse.

        **参数解释** : 服务器所属的超节点资源ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hypernode_id of this ShowNodeResponse.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ShowNodeResponse.

        **参数解释** : 服务器所属的超节点资源ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hypernode_id: The hypernode_id of this ShowNodeResponse.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def status(self):
        r"""Gets the status of this ShowNodeResponse.

        **参数解释**: 节点状态。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - TERMINATED：节点已删除。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。 

        :return: The status of this ShowNodeResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowNodeResponse.

        **参数解释**: 节点状态。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - TERMINATED：节点已删除。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。 

        :param status: The status of this ShowNodeResponse.
        :type status: str
        """
        self._status = status

    @property
    def status_reason(self):
        r"""Gets the status_reason of this ShowNodeResponse.

        **参数解释** : 节点处于中间态或错误状态时的原因说明，正常状态时为空。 **取值范围** : 最长256字符。 

        :return: The status_reason of this ShowNodeResponse.
        :rtype: str
        """
        return self._status_reason

    @status_reason.setter
    def status_reason(self, status_reason):
        r"""Sets the status_reason of this ShowNodeResponse.

        **参数解释** : 节点处于中间态或错误状态时的原因说明，正常状态时为空。 **取值范围** : 最长256字符。 

        :param status_reason: The status_reason of this ShowNodeResponse.
        :type status_reason: str
        """
        self._status_reason = status_reason

    @property
    def frozen_status(self):
        r"""Gets the frozen_status of this ShowNodeResponse.

        **参数解释**: 冻结状态，非冻结状态时此状态值为空。 **取值范围**:  - ARREAR,DELETABLE：处于欠费冻结可删除状态。 - POLICE,UNDELETABLE：处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE：处于违规冻结可删除状态。 

        :return: The frozen_status of this ShowNodeResponse.
        :rtype: list[str]
        """
        return self._frozen_status

    @frozen_status.setter
    def frozen_status(self, frozen_status):
        r"""Sets the frozen_status of this ShowNodeResponse.

        **参数解释**: 冻结状态，非冻结状态时此状态值为空。 **取值范围**:  - ARREAR,DELETABLE：处于欠费冻结可删除状态。 - POLICE,UNDELETABLE：处于公安冻结不可删除状态。 - ILLEGAL,DELETABLE：处于违规冻结可删除状态。 

        :param frozen_status: The frozen_status of this ShowNodeResponse.
        :type frozen_status: list[str]
        """
        self._frozen_status = frozen_status

    @property
    def network_interfaces(self):
        r"""Gets the network_interfaces of this ShowNodeResponse.

        **参数解释** : VPC网口信息。 **取值范围** : 不涉及。 

        :return: The network_interfaces of this ShowNodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterface`]
        """
        return self._network_interfaces

    @network_interfaces.setter
    def network_interfaces(self, network_interfaces):
        r"""Sets the network_interfaces of this ShowNodeResponse.

        **参数解释** : VPC网口信息。 **取值范围** : 不涉及。 

        :param network_interfaces: The network_interfaces of this ShowNodeResponse.
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterface`]
        """
        self._network_interfaces = network_interfaces

    @property
    def market_info(self):
        r"""Gets the market_info of this ShowNodeResponse.

        :return: The market_info of this ShowNodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.NodeResponseBodyMarketInfo`
        """
        return self._market_info

    @market_info.setter
    def market_info(self, market_info):
        r"""Sets the market_info of this ShowNodeResponse.

        :param market_info: The market_info of this ShowNodeResponse.
        :type market_info: :class:`huaweicloudsdkaics.v2.NodeResponseBodyMarketInfo`
        """
        self._market_info = market_info

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowNodeResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The created_at of this ShowNodeResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowNodeResponse.

        **参数解释**: 资源或操作的创建时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param created_at: The created_at of this ShowNodeResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowNodeResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The updated_at of this ShowNodeResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowNodeResponse.

        **参数解释**: 资源或操作的更新时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param updated_at: The updated_at of this ShowNodeResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def provider_resource_info(self):
        r"""Gets the provider_resource_info of this ShowNodeResponse.

        :return: The provider_resource_info of this ShowNodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ProviderResourceInfo`
        """
        return self._provider_resource_info

    @provider_resource_info.setter
    def provider_resource_info(self, provider_resource_info):
        r"""Sets the provider_resource_info of this ShowNodeResponse.

        :param provider_resource_info: The provider_resource_info of this ShowNodeResponse.
        :type provider_resource_info: :class:`huaweicloudsdkaics.v2.ProviderResourceInfo`
        """
        self._provider_resource_info = provider_resource_info

    @property
    def volumes(self):
        r"""Gets the volumes of this ShowNodeResponse.

        **参数解释** : 节点服务器磁盘信息。 **取值范围** : 不涉及。 

        :return: The volumes of this ShowNodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Volume`]
        """
        return self._volumes

    @volumes.setter
    def volumes(self, volumes):
        r"""Sets the volumes of this ShowNodeResponse.

        **参数解释** : 节点服务器磁盘信息。 **取值范围** : 不涉及。 

        :param volumes: The volumes of this ShowNodeResponse.
        :type volumes: list[:class:`huaweicloudsdkaics.v2.Volume`]
        """
        self._volumes = volumes

    @property
    def tags(self):
        r"""Gets the tags of this ShowNodeResponse.

        **参数解释** : 租户标签。 **取值范围** : 不涉及。 

        :return: The tags of this ShowNodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ShowNodeResponse.

        **参数解释** : 租户标签。 **取值范围** : 不涉及。 

        :param tags: The tags of this ShowNodeResponse.
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        self._tags = tags

    @property
    def image_id(self):
        r"""Gets the image_id of this ShowNodeResponse.

        **参数解释** : 服务器镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The image_id of this ShowNodeResponse.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this ShowNodeResponse.

        **参数解释** : 服务器镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param image_id: The image_id of this ShowNodeResponse.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def slice_index(self):
        r"""Gets the slice_index of this ShowNodeResponse.

        **参数解释**: 超节点下节点的切片索引id，相同的索引id表示节点在同一个切片内。 **取值范围**: 不涉及。 

        :return: The slice_index of this ShowNodeResponse.
        :rtype: int
        """
        return self._slice_index

    @slice_index.setter
    def slice_index(self, slice_index):
        r"""Sets the slice_index of this ShowNodeResponse.

        **参数解释**: 超节点下节点的切片索引id，相同的索引id表示节点在同一个切片内。 **取值范围**: 不涉及。 

        :param slice_index: The slice_index of this ShowNodeResponse.
        :type slice_index: int
        """
        self._slice_index = slice_index

    @property
    def arch(self):
        r"""Gets the arch of this ShowNodeResponse.

        :return: The arch of this ShowNodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ShowNodeResponse.

        :param arch: The arch of this ShowNodeResponse.
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ShowNodeResponse.

        :return: The generation of this ShowNodeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ShowNodeResponse.

        :param generation: The generation of this ShowNodeResponse.
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        self._generation = generation

    @property
    def metadata(self):
        r"""Gets the metadata of this ShowNodeResponse.

        **参数解释**: 节点元数据。 **取值范围**: 不涉及。 

        :return: The metadata of this ShowNodeResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ShowNodeResponse.

        **参数解释**: 节点元数据。 **取值范围**: 不涉及。 

        :param metadata: The metadata of this ShowNodeResponse.
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        self._metadata = metadata

    def to_dict(self):
        import warnings
        warnings.warn("ShowNodeResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowNodeResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
